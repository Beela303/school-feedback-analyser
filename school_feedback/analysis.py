"""Core text cleaning and theme analysis for school feedback."""
from __future__ import annotations

import re
from collections import Counter
from typing import Iterable

import pandas as pd

REQUIRED_COLUMNS = {"comment"}
THEMES = {
    "Sanitation": ["toilet", "toilets", "washroom", "soap", "tissue", "dirty", "cleaning"],
    "Transport": ["bus", "transport", "late", "schedule", "unreliable"],
    "Teaching": ["teacher", "teachers", "teaching", "lesson", "lessons", "explain", "explains", "feedback"],
    "Facilities": ["classroom", "classrooms", "fan", "fans", "hot", "internet", "connection", "wifi"],
    "Food": ["food", "cafeteria", "lunch", "menu", "cold", "fresh", "expensive"],
    "Library": ["library", "books", "book", "study", "staff"],
    "Sports": ["sports", "football", "field", "activities"],
}
# Generic words are deliberately excluded; they rarely identify a school issue.
STOP_WORDS = {
    "the", "a", "an", "and", "or", "but", "is", "are", "was", "were",
    "be", "been", "being", "to", "of", "in", "on", "at", "for", "with",
    "it", "this", "that", "there", "their", "our", "my", "we", "i",
    "you", "they", "he", "she", "do", "does", "not", "no", "very",
    "too", "more", "again", "almost", "often", "please", "thank", "you",
    "good", "like", "enjoy", "school", "need", "needs", "get", "gets",
    "has", "have", "had", "from", "as", "by", "up", "well",
}
MIN_TOKEN_LENGTH = 2


def normalize_text(value: object) -> str:
    """Lowercase, remove URLs/punctuation, and collapse whitespace."""
    if pd.isna(value):
        return ""
    text = str(value).lower()
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)
    text = re.sub(r"[^a-z0-9\s']", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def tokenize(text: str) -> list[str]:
    """Return useful tokens after normalization and basic noise filtering."""
    normalized = normalize_text(text)
    return [
        token for token in normalized.split()
        if len(token) >= MIN_TOKEN_LENGTH
        and token not in STOP_WORDS
        and not token.isdigit()
    ]


def load_feedback(source: str | pd.DataFrame) -> pd.DataFrame:
    """Load CSV or copy a DataFrame; validate and prepare standard columns."""
    frame = pd.read_csv(source) if isinstance(source, str) else source.copy()
    missing = REQUIRED_COLUMNS - set(frame.columns)
    if missing:
        raise ValueError(f"Missing required column(s): {', '.join(sorted(missing))}")

    if "feedback_id" not in frame:
        frame["feedback_id"] = range(1, len(frame) + 1)
    if "date" not in frame:
        frame["date"] = pd.NaT
    if "rating" not in frame:
        frame["rating"] = pd.NA

    frame["comment"] = frame["comment"].fillna("").astype(str)
    frame["normalized"] = frame["comment"].map(normalize_text)
    frame["tokens"] = frame["normalized"].map(tokenize)
    frame["is_empty"] = frame["normalized"].eq("")
    frame["is_noise"] = frame["tokens"].map(len).lt(2) & ~frame["is_empty"]
    frame["date"] = pd.to_datetime(frame["date"], errors="coerce")
    frame["rating"] = pd.to_numeric(frame["rating"], errors="coerce")
    return frame


def assign_themes(tokens: Iterable[str]) -> list[str]:
    """Assign zero or more themes using transparent keyword matching."""
    token_set = set(tokens)
    matched = []
    for theme, keywords in THEMES.items():
        if token_set.intersection(keywords):
            matched.append(theme)
    return matched


def analyse_feedback(frame: pd.DataFrame) -> dict:
    """Produce explainable theme counts, quality indicators, and examples."""
    data = load_feedback(frame)
    usable = data.loc[~data["is_empty"] & ~data["is_noise"]].copy()
    usable["themes"] = usable["tokens"].map(assign_themes)

    theme_rows = []
    for theme in THEMES:
        matches = usable[usable["themes"].map(lambda values: theme in values)]
        theme_rows.append({
            "theme": theme,
            "count": int(len(matches)),
            "percentage": round((len(matches) / len(usable) * 100), 1) if len(usable) else 0.0,
            "examples": matches["comment"].head(3).tolist(),
        })

    themes = sorted(theme_rows, key=lambda row: (-row["count"], row["theme"]))
    return {
        "total_rows": int(len(data)),
        "usable_comments": int(len(usable)),
        "empty_comments": int(data["is_empty"].sum()),
        "noise_comments": int(data["is_noise"].sum()),
        "unmatched_comments": int(usable["themes"].map(len).eq(0).sum()),
        "duplicate_comments": int(usable["normalized"].duplicated().sum()),
        "average_rating": round(float(usable["rating"].mean()), 2) if usable["rating"].notna().any() else None,
        "themes": themes,
        "limitations": [
            "Themes are assigned by a small, transparent keyword dictionary, not by human understanding.",
            "One comment can match multiple themes, so theme percentages can add up to more than 100%.",
            "Counts show how often a topic appeared, not how severe it is or what caused it.",
            "Review original comments and consult students before making decisions.",
        ],
    }


def top_terms(frame: pd.DataFrame, limit: int = 10) -> list[dict]:
    """Count non-stopword tokens among usable comments."""
    data = load_feedback(frame)
    usable = data.loc[~data["is_empty"] & ~data["is_noise"], "tokens"]
    counts = Counter(token for row in usable for token in row)
    return [{"term": term, "count": count} for term, count in counts.most_common(limit)]
