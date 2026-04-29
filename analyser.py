import torch
import nltk
from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification,
    pipeline
)

from utils.lexicon import literary_lexicon


class Analyzer:
    def __init__(self, lexicon, device=None):
        if device is None:
            self.device_type = "cuda" if torch.cuda.is_available() else "cpu"
            self.device_id = 0 if torch.cuda.is_available() else -1
        else:
            self.device_type = device
            self.device_id = 0 if device == "cuda" else -1

        print(f"--- Initializing Engine on {self.device_type.upper()} ---")

        self.ner_executor = pipeline(
            "ner",
            model="dslim/bert-base-NER",
            aggregation_strategy="simple",
            device=self.device_id
        )

        sent_model_name = "yangheng/deberta-v3-base-absa-v1.1"
        self.tokenizer = AutoTokenizer.from_pretrained(sent_model_name)
        self.model = AutoModelForSequenceClassification.from_pretrained(sent_model_name).to(self.device_type)
        self.model.eval()

        self.label_map = {"Positive": 1, "Neutral": 0, "Negative": -1}

    def extract_aspects(self, text):
        """
        Hybrid Extraction: Finds Entities via NER and Literary Concepts via POS/Lexicon.
        """
        entities = self.ner_executor(text)
        found_entities = [ent['word'] for ent in entities]

        tokens = nltk.word_tokenize(text)
        tagged = nltk.pos_tag(tokens)

        concepts = [word.lower() for word, tag in tagged
                    if tag in ('NN', 'NNS') and word.lower() in literary_lexicon]

        return list(set(found_entities + concepts))

    def analyze_reviews(self, text):
        aspects = self.extract_aspects(text)
        if not aspects:
            print("No aspects detected.")
            return

        encoded = self.tokenizer([text] * len(aspects), aspects, padding=True,
                                     truncation=True, max_length=512, return_tensors="pt").to(self.device_type)

        with torch.no_grad():
            outputs = self.model(**encoded)

        probs = torch.softmax(outputs.logits, dim=-1)
        labels_ids = torch.argmax(probs, dim=-1)
        confs = torch.max(probs, dim=-1).values

        aspect_details = []
        total_score = 0
        total_conf = 0

        for i, aspect in enumerate(aspects):
            label = self.model.config.id2label[labels_ids[i].item()]
            score = self.label_map.get(label, 0)
            conf = confs[i].item()

            aspect_details.append({
                    "aspect": aspect,
                    "sentiment": label,
                    "score": score,
                    "confidence": round(conf, 4)
                })
            total_score += score
            total_conf += conf

        return {
                "summary": {
                    "overall_sentiment_score": round(total_score / len(aspects), 4),
                    "overall_confidence": round(total_conf / len(aspects), 4)
                },
                "details": aspect_details
        }