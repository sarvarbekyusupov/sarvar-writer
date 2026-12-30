"""Check one published text against inclusive word limits, using stdin only."""
import argparse
import re
import sys


def word_count(text):
    # Count Uzbek affixes, contractions and hyphenated terms as part of a word.
    # Ignore isolated punctuation and emoji. Count each bare URL as one word.
    text = re.sub(r"\[([^\]\n]+)\]\(https?://[^)\n]+\)", r"\1", text)
    return sum(any(c.isalnum() for c in token) for token in text.split())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min", type=int, default=0, dest="low")
    parser.add_argument("--max", type=int, dest="high")
    args = parser.parse_args()
    if args.low < 0 or (args.high is not None and args.high < args.low):
        parser.error("Use a nonnegative minimum no greater than the maximum.")
    n = word_count(sys.stdin.read())
    print(n)
    if n < args.low:
        print(f"Short by {args.low - n} words.", file=sys.stderr)
        return 1
    if args.high is not None and n > args.high:
        print(f"Over by {n - args.high} words.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
