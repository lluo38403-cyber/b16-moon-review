"""The Moon's Review — one-line entry for make.fun.

The brief asks for the Moon's review of humanity, in a single
line. The entry below gives the Moon a weary, four-billion-year
perspective: it has spent eons moving the oceans, and when people
finally look up, all they want from it is nicer light for their
photos. The humour comes from the mismatch between cosmic scale
and a very small, very human request.

The script only validates the line and writes it to entry.txt.
It makes no network calls and has no other side effects, so the
entry it produces is exactly the text quoted above, every run.
"""

import os

ENTRY = """Four billion years pulling your tides, and the species that finally looked up just asked me for better lighting."""

LIMIT = 140


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"entry must be 1-{LIMIT} characters, got {len(text)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"Characters: {len(text)}")
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
