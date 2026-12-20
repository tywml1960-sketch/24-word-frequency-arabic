"""Word frequency for Arabic text.

Counting Arabic words without normalization misleads: "إبراهيم" and "ابراهيم"
become two words, and the definite-article forms fill the list. Normalize
first, then count.
"""

from __future__ import annotations

import re
from collections import Counter

DIACRITICS = re.compile("[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed]")
LETTER_MAP = str.maketrans({"أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا", "ى": "ي", "ة": "ه"})
ARABIC_PUNCT = "،؛؟۔٪\u060c\u061b\u061f\u066a\u066b\u066c\u06d4"

STOPWORDS = {
    "من", "في", "على", "عن", "مع", "هذا", "هذه", "ذلك", "التي", "الذي", "كان",
    "كانت", "هو", "هي", "هم", "انا", "انت", "نحن", "كل", "ما", "لا", "او", "ثم",
    "الى", "قد", "لقد", "اذا", "حتى", "بين", "قبل", "بعد", "كما", "و", "ف", "ب",
    "the", "a", "an", "of", "to", "in", "on", "and", "or", "is", "are", "was",
}


def tokenize(text: str) -> list[str]:
    text = DIACRITICS.sub("", text).translate(LETTER_MAP).replace("\u0640", "")
    for mark in ARABIC_PUNCT:
        text = text.replace(mark, " ")
    return [word for word in re.findall(r"\w+", text.lower()) if len(word) > 1]


def count_words(text: str, remove_stopwords: bool = True) -> Counter:
    tokens = tokenize(text)
    if remove_stopwords:
        tokens = [token for token in tokens if token not in STOPWORDS]
    return Counter(tokens)


def ngrams(text: str, size: int = 2, remove_stopwords: bool = False) -> Counter:
    if size < 1:
        raise ValueError("حجم الـ ngram لازم يكون 1 على الأقل")
    tokens = tokenize(text)
    if remove_stopwords:
        tokens = [token for token in tokens if token not in STOPWORDS]
    return Counter(" ".join(tokens[i : i + size]) for i in range(len(tokens) - size + 1))


def top_words(text: str, limit: int = 10, remove_stopwords: bool = True) -> list[tuple[str, int]]:
    return count_words(text, remove_stopwords=remove_stopwords).most_common(limit)
