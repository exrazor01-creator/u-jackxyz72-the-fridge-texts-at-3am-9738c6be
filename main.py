#!/usr/bin/env python3
"""The Fridge Texts at 3AM: one dry, slightly needy text from the fridge.

Gate: /output/entry.txt, UTF-8, 1-160 characters, not only whitespace.
Candidates weighed: the yogurt that has outlived three relationships, the
handfuls of shredded cheese eaten straight from the bag, the light left on
for nobody. The winner keeps the most recognisable 3am ritual -- opening
the door again and again, taking nothing -- and lets the fridge notice
what it has been reduced to.
"""
import os

TEXT = (
    "Third visit tonight and you've taken nothing. I'm not a fridge "
    "anymore, I'm a nightlight with snacks. Close me gently, at least."
)
LIMIT = 160


def validate(text):
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, gate is {LIMIT}")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main():
    validate(TEXT)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    with open(out, encoding="utf-8") as fh:
        if fh.read() != TEXT:
            raise RuntimeError("read-back mismatch")
    print(f"{len(TEXT)} chars: {TEXT}")


if __name__ == "__main__":
    main()
