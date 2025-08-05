import json
import re

def load_keyword_dict(path):
    """
    Load keyword dictionary from JSON file.
    Assigns +1 for positive keywords, -1 for negative, 0 for neutral.
    Returns a dict mapping keyword (lowercase) to weight.
    """
    raw = json.load(open(path))
    kd = {}
    for label, keywords in raw.items():
        weight = 1.0 if label == "positive" else -1.0 if label == "negative" else 0.0
        for kw in keywords:
            kd[kw.lower()] = weight
    return kd

def clean_text(text):
    """
    Convert text to lowercase and remove non-alphanumeric characters except spaces.
    Returns cleaned text.
    """
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return text

def score_sentiment(text, keyword_dict):
    """
    Calculate sentiment score by summing weights of keywords found in text.
    Uses cleaned lowercase text for matching.
    """
    txt = clean_text(text)
    score = 0.0
    for kw, w in keyword_dict.items():
        if kw in txt:
            score += w
    return score
