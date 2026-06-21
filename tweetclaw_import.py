import csv
import io
import json


TEXT_KEYS = ("text", "full_text", "tweet_text", "content", "body")
NESTED_KEYS = ("tweet", "data", "attributes")


def parse_tweetclaw_export(raw_bytes, filename):
    """Extract tweet text from TweetClaw JSON, JSONL, or CSV exports."""
    text = raw_bytes.decode("utf-8-sig")
    filename_lower = filename.lower()

    if filename_lower.endswith(".csv"):
        return _parse_csv(text)
    if filename_lower.endswith(".jsonl") or filename_lower.endswith(".ndjson"):
        return _parse_jsonl(text)
    return _parse_json(text)


def _parse_json(text):
    data = json.loads(text)
    if isinstance(data, dict):
        for key in ("tweets", "results", "items", "data"):
            value = data.get(key)
            if isinstance(value, list):
                return _extract_texts(value)
        return _extract_texts([data])
    if isinstance(data, list):
        return _extract_texts(data)
    return []


def _parse_jsonl(text):
    rows = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped:
            rows.append(json.loads(stripped))
    return _extract_texts(rows)


def _parse_csv(text):
    reader = csv.DictReader(io.StringIO(text))
    rows = list(reader)
    if not rows:
        return []

    text_column = None
    for key in TEXT_KEYS:
        if key in rows[0]:
            text_column = key
            break
    if text_column is None:
        return []

    return [row[text_column].strip() for row in rows if row.get(text_column, "").strip()]


def _extract_texts(items):
    texts = []
    for item in items:
        value = _find_text(item)
        if value:
            texts.append(value)
    return texts


def _find_text(item):
    if isinstance(item, str):
        stripped = item.strip()
        return stripped or None
    if not isinstance(item, dict):
        return None

    for key in TEXT_KEYS:
        value = item.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()

    for key in NESTED_KEYS:
        nested = item.get(key)
        value = _find_text(nested)
        if value:
            return value

    return None
