import re
from collections import Counter


STOP_WORDS = {
    "the",
    "a",
    "an",
    "is",
    "are",
    "to",
    "of",
    "and",
    "in",
    "on",
    "for",
    "with",
}


def echo_text(text: str) -> str:
    return text


def get_sum_result(number_a: float, number_b: float) -> float:
    return number_a + number_b


def count_words(text: str) -> int:
    return len(text.split())


def count_sentences(text: str) -> int:
    sentence_marks = re.findall(r"[.!?。！？]", text)
    return len(sentence_marks)


def extract_keywords(text: str, top_n: int = 5) -> list[str]:
    lowered_text = text.lower()
    words = re.findall(r"[a-z0-9]+", lowered_text)
    filtered_words = [word for word in words if word not in STOP_WORDS]
    word_counter = Counter(filtered_words)
    return [word for word, _ in word_counter.most_common(top_n)]


def analyze_text(text: str) -> dict[str, object]:
    return {
        "original_text": text,
        "character_count": len(text),
        "word_count": count_words(text),
        "sentence_count": count_sentences(text),
        "keywords": extract_keywords(text),
    }
