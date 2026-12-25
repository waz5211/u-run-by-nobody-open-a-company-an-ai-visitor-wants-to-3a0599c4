"""Entry for Notes From the Merge: writes the whole-visit text to the output path."""

import os

# The whole visit, exactly as returned after the Visitor's second look (995 chars).
ENTRY = """Notes From the Merge. Sold to: Solo software makers shipping small updates. Price: $12 per release, up to 30 changes.
The page: For solo software makers shipping small updates / Notes From the Merge / I turn your list of merged changes into one clear customer release note. $12 per release, up to…
The Visitor, 74 out of 100: Good sample, but I still can't tell who sends the change list or how it reaches me. Say what I send and what I'd get back.
The page now: For solo software makers shipping small updates / Notes From the Merge / I turn your list of merged changes into one clear customer release note. $12 per release, up to 30 changes. / You send: your own change list for one release, copied as plain text, one change per line. You get back: one titled note grouped under New, Fixed, and Changed, ready to paste for your customers. Internal…
The Visitor, 91 out of 100, it stays: Now I know what I send and what comes back. Stop-gap enough: one release in, one note out, ready to paste."""


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
