"""Offline bilingual ticket classifier. Synthetic examples only."""
import argparse
import csv
import json
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import classification_report, accuracy_score

ROOT = Path(__file__).parent
KEYWORDS = {"billing": ("invoice", "charge", "счёт", "оплат"),
            "access": ("password", "login", "парол", "войти"),
            "delivery": ("parcel", "shipment", "посыл", "достав")}


def read(split):
    with (ROOT / "data" / f"{split}.csv").open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def train():
    rows = read("train")
    model = make_pipeline(TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5)),
                          LogisticRegression(C=7, max_iter=500, random_state=42))
    return model.fit([r["text"] for r in rows], [r["queue"] for r in rows])


def route(model, message, threshold=0.50):
    scores = model.predict_proba([message])[0]
    best = scores.argmax()
    return {"candidate": str(model.classes_[best]), "score": round(float(scores[best]), 4),
            "route": str(model.classes_[best]) if scores[best] >= threshold else "review"}


def baseline(message):
    hits = [q for q, words in KEYWORDS.items() if any(w in message.lower() for w in words)]
    return hits[0] if len(hits) == 1 else "review"


def evaluate(model):
    rows = read("test")
    truth = [r["queue"] for r in rows]
    decisions = [route(model, r["text"]) for r in rows]
    predicted = [d["candidate"] for d in decisions]
    return {"top1_accuracy": accuracy_score(truth, predicted),
            "keyword_accuracy": accuracy_score(truth, [baseline(r["text"]) for r in rows]),
            "auto_routed": sum(d["route"] != "review" for d in decisions), "total": len(rows),
            "per_queue": classification_report(truth, predicted, output_dict=True, zero_division=0),
            "examples": [dict(**r, **d) for r, d in zip(rows, decisions)]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("message", nargs="?")
    args = parser.parse_args()
    model = train()
    print(json.dumps(route(model, args.message) if args.message else evaluate(model), ensure_ascii=False, indent=2))
