import tempfile
import unittest
from pathlib import Path

from word_freq import count_words, ngrams, top_words
from word_freq.cli import main

TEXT = "الذكاء الاصطناعي بيساعد الناس. الذكاء الاصطناعي في كل حاجة. الإصدار الجديد من الذكاء"


class TestCounting(unittest.TestCase):
    def test_normalizes_hamza(self):
        self.assertEqual(count_words("إصدار اصدار").most_common(1)[0][1], 2)

    def test_stopwords_removed(self):
        counts = count_words("الكتاب في البيت على المكتب")
        self.assertNotIn("في", counts)
        self.assertIn("الكتاب", counts)

    def test_stopwords_kept_when_asked(self):
        self.assertIn("في", count_words("الكتاب في البيت", remove_stopwords=False))

    def test_top_words_order(self):
        self.assertEqual(top_words(TEXT, limit=3)[0][0], "الذكاء")

    def test_ngrams(self):
        self.assertIn("الذكاء الاصطناعي", ngrams("الذكاء الاصطناعي بيساعد", size=2))

    def test_bad_ngram_size(self):
        with self.assertRaises(ValueError):
            ngrams("نص", size=0)


class TestCli(unittest.TestCase):
    def test_report(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "text.txt"
            path.write_text(TEXT, encoding="utf-8")
            self.assertEqual(main([str(path), "--top", "5"]), 0)

    def test_bigram_report(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "text.txt"
            path.write_text(TEXT, encoding="utf-8")
            self.assertEqual(main([str(path), "--ngram", "2"]), 0)

    def test_missing_file(self):
        self.assertEqual(main(["/tmp/no-such.txt"]), 2)


if __name__ == "__main__":
    unittest.main()
