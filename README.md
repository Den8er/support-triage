# Support routing

[English](README.md) · [Русский](README.ru.md) · [Open live demo](https://den8er.github.io/support-triage/?lang=en)

Route English and Russian tickets locally. Compare a text classifier with keyword rules and inspect uncertain decisions.

[![Support routing](docs/preview.png)](https://den8er.github.io/support-triage/?lang=en)

## Evaluate the classifier

From the repository root, use Python 3.11. Create an environment with `python -m venv .venv`. Activate it using `.\.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` on macOS/Linux.

```sh
python -m pip install -r requirements.txt
python triage.py
python -m pytest -q
```

Try `python triage.py "Please resend my invoice"`. [Evaluation with per-class metrics](docs/evaluation.json).

## How it works

Read `data/train.csv` (48 synthetic tickets) and `data/test.csv` (18 separate examples). `triage.py` fits character-level TF-IDF features and logistic regression. Top-1 accuracy evaluates the model before abstention. Coverage counts tickets routed at a score of at least 0.50. The threshold is illustrative and the small sample does not estimate production accuracy.

The `docs/` directory contains the static case study with sample results. Use the Python entry point above to work with your own inputs.

Denis Matskov · Data Scientist & AI Trainer · [Portfolio](https://den8er.github.io/Den8er/?lang=en)
