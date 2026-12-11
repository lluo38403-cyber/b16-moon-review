"""Entry generator: The Moon's Review of Earth.

One line, at most 140 characters, in the voice of the Moon reviewing
Earth after four billion years: it pulls the tides, watches the one
species that finally looked up, and gets asked for better lighting.
Quietly devastating beats generic poetry.
Writes the entry text to /output/entry.txt and prints it."""

import os

ENTRY = """Four billion years pulling your tides, and the species that finally looked up just asked me for better lighting."""

LIMIT = 140


def main():
    text = ENTRY.strip()
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"entry is {len(text)} chars, outside 1-{LIMIT}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(f"[{len(text)} chars]")


if __name__ == "__main__":
    main()
