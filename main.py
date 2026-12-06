"""Best One Line of Python — make.fun entry.

The winning line (original construction, verified to run): pipe any text
into stdin and it prints a top-10 word-frequency histogram — right-aligned
words, counts, and a bar chart — in a single line of Python. It replaces a
whole `sort | uniq -c | sort -nr | head` pipeline, with no imports beyond
__import__ and no setup at all.

    echo "hello world hello" | python3 -c "<the line>"
"""

from pathlib import Path

LINE = (
    "print('\\n'.join(f\"{w:>12} {n:3} {'\u2588'*min(n,40)}\" "
    "for w,n in __import__('collections').Counter(open(0).read().split()).most_common(10)))"
)


def write_entry():
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(LINE, encoding="utf-8")


def main():
    write_entry()


if __name__ == "__main__":
    main()
