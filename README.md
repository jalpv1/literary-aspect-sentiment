# Literary Aspect Sentiment on Goodreads Reviews

Which parts of a book do readers praise or criticize, and how closely do those opinions track the star rating?

A star rating says *whether* a reader liked a book, not *why*. This project turns free-text Goodreads reviews into aspect-level sentiment (plot, pacing, prose, characters, …), groups the aspects into five literary categories, and checks which categories move with the rating.

## Results

Run on **5,876 reviews of 4,394 books**, which produced **48,708 aspect-level judgments**.

| | |
|---|---|
| Mean star rating | 3.90 / 5 |
| Mean review sentiment (−1 to +1) | 0.47 |
| Mean model confidence | 0.80 |

**Sentiment by literary category** (aspects that matched a category; `n` = number of aspect mentions)

![Average sentiment per literary category](results/figures/category_sentiment.png)

- Readers are positive about every category, which fits a rating distribution that skews high.
- *Genre & Setting* and *Characterization* score highest. *Literary Devices & Themes* scores lowest, but it has only 308 mentions, so treat that number with care.

**Which categories move with the rating?**

![Correlation between category sentiment and star rating](results/figures/category_rating_correlation.png)

- Sentiment about *Characterization* (r = 0.56) and *Writing & Style* (r = 0.55) correlates most strongly with the star rating. *Literary Devices & Themes* correlates least (r = 0.44).
- The categories also correlate strongly with each other (r = 0.76–0.88). A reviewer who likes a book tends to like everything about it, so the gap between categories is modest and says little about causes.

More charts (rating and confidence distributions) are in [`results/figures/`](results/figures) and in the notebook.

## How it works

```
Goodreads review JSON
        │  join review sentences into one text
        ▼
 Aspect extraction  ──  NER (dslim/bert-base-NER)          people, places, works
        │               + NLTK POS tagging filtered by a   literary nouns:
        │                 hand-built lexicon                 plot, pacing, prose, …
        ▼
 Aspect-based sentiment  ──  yangheng/deberta-v3-base-absa-v1.1
        │   (review text, aspect) → Positive / Neutral / Negative + confidence
        ▼
 Aggregation  ──  label → +1 / 0 / −1; review score = mean over its aspects
        ▼
 reviews_summary.csv   aspects_detail.csv   →   results/results_analysis.ipynb
```

- **Hybrid extraction.** NER alone finds names rather than literary concepts, and a lexicon alone misses everything else. Using both gives the sentiment model a broad set of aspects to score.
- **Aspect-based sentiment, not whole-review sentiment.** A review can praise the prose and dislike the ending. Scoring each aspect separately preserves that.
- **Categories.** [`results/map.py`](results/map.py) groups the ~250 lexicon terms into five categories: Narrative & Structure, Characterization, Writing & Style, Literary Devices & Themes, Genre & Setting. Aspects that match none of them are labelled `Other`.

## Project layout

| Path | Purpose |
|---|---|
| [`analyser.py`](analyser.py) | `Analyzer` class: aspect extraction and sentiment scoring |
| [`pipeline.py`](pipeline.py) | Streams the dataset through the analyzer and writes the two CSVs |
| [`utils/lexicon.py`](utils/lexicon.py) | Hand-built literary vocabulary |
| [`results/map.py`](results/map.py) | Lexicon term → category mapping |
| [`results/results_analysis.ipynb`](results/results_analysis.ipynb) | Exploratory analysis and charts |

## Running it

Requires Python 3.11+ and [uv](https://docs.astral.sh/uv/) (or any tool that can install `pyproject.toml`).

```bash
uv sync
```

NLTK needs its tokenizer and tagger data once:

```bash
uv run python -c "import nltk; nltk.download('punkt_tab'); nltk.download('averaged_perceptron_tagger_eng')"
```

**Data.** Download `goodreads_reviews_spoiler.json.gz` from the [UCSD Book Graph](https://mengtingwan.github.io/data/goodreads.html), unzip it, and place it at `data/goodreads_reviews_spoiler.json`. The data is not included in this repo.

**Run the pipeline** from the project root. It downloads the two Hugging Face models on first use and uses a GPU if one is available.

```bash
uv run python pipeline.py
```

This writes `reviews_summary.csv` and `aspects_detail.csv` to the current directory.

**Open the notebook** from inside `results/` (it reads `../reviews_summary.csv` and imports `map.py` from its own folder).
