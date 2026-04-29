import json
import csv
from analyser import Analyzer
from utils.lexicon import literary_lexicon

INPUT_PATH = "data/goodreads_reviews_spoiler.json"
SUMMARY_CSV = "reviews_summary.csv"
ASPECTS_CSV = "aspects_detail.csv"


def main():
    analyzer = Analyzer(lexicon=literary_lexicon)

    try:
        with open(INPUT_PATH, 'r', encoding='utf-8') as f_in, \
                open(SUMMARY_CSV, 'w', newline='', encoding='utf-8') as f_sum, \
                open(ASPECTS_CSV, 'w', newline='', encoding='utf-8') as f_asp:

            writer_sum = csv.writer(f_sum)
            writer_asp = csv.writer(f_asp)

            writer_sum.writerow(["review_id", "book_id", "rating",  "overall_score", "avg_confidence"])
            writer_asp.writerow(["review_id", "aspect", "sentiment", "score", "confidence"])

            for i, line in enumerate(f_in):
                try:
                    data = json.loads(line)
                    review_id = data.get("review_id")
                    book_id = data.get("book_id")
                    rating = data.get("rating")

                    full_text = " ".join([str(s[1]) for s in data.get("review_sentences", [])])

                    results = analyzer.analyze_reviews(full_text)
                    print(results)

                    if results and 'summary' in results and 'details' in results:
                        writer_sum.writerow([
                            review_id,
                            book_id,
                            rating,
                            results['summary'].get('overall_sentiment_score', 0),
                            results['summary'].get('overall_confidence', 0)
                        ])

                        # Write Details
                        for aspect in results['details']:
                            writer_asp.writerow([
                                review_id,
                                aspect.get('aspect'),
                                aspect.get('sentiment'),
                                aspect.get('score'),
                                aspect.get('confidence')
                            ])

                        if i % 10 == 0:
                            f_sum.flush()
                            f_asp.flush()
                            print(f"Saved review {i}: {review_id}")

                except Exception as inner_e:
                    print(f"Error processing line {i}: {inner_e}")
                    continue
    except Exception as e:
        print(f"Critical Error: {e}")


if __name__ == "__main__":
    main()