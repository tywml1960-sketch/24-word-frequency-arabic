"""word_freq — تكرار الكلمات في نص عربي، مع إزالة كلمات الوقف."""

from .count import STOPWORDS, count_words, ngrams, top_words

__all__ = ["STOPWORDS", "count_words", "ngrams", "top_words"]
__version__ = "1.0.0"
