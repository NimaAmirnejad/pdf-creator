# PDF Creator

A small Python script that builds a one-page-per-topic PDF from a CSV list.

- `topics.csv` — input: a `Topic` column with one topic per row
- `main.py` — renders `output.pdf`, one styled page per topic

## Run

```bash
pip install -r requirements.txt
python main.py
```

`output.pdf` is generated output and is gitignored; it appears after the first run.
