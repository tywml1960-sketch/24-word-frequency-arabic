"""CLI: frequency report for text files."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .count import ngrams, top_words


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="word-freq", description="تكرار الكلمات")
    parser.add_argument("files", nargs="+")
    parser.add_argument("--top", type=int, default=15)
    parser.add_argument("--keep-stopwords", action="store_true")
    parser.add_argument("--ngram", type=int, default=1)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    parts = []
    for name in args.files:
        path = Path(name)
        if not path.exists():
            print(f"الملف مش موجود: {path}", file=sys.stderr)
            return 2
        parts.append(path.read_text(encoding="utf-8", errors="replace"))
    text = "\n".join(parts)

    if args.ngram > 1:
        result = ngrams(text, size=args.ngram).most_common(args.top)
    else:
        result = top_words(text, limit=args.top, remove_stopwords=not args.keep_stopwords)
    if args.json:
        print(json.dumps(result, ensure_ascii=False))
        return 0
    for word, count in result:
        print(f"{count:>5}  {word}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
