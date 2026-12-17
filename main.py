"""The Pillow's Alibi: One Funny Line — make.fun entry.

Variants considered (lessons check: pillow voice, exact
numbers as evidence, end on the reversal, under 150 chars):
1. You were dreaming about being on time, I protected the
   dream (rejected: explains itself, no evidence).
2. I am 80% feathers, 20% your bad decisions (rejected:
   a ratio joke anyone could say, not a pillow's alibi).
3. 9 extra minutes at the perfect angle, 4 alarms, you
   negotiated with it not me (picked: numbers, alibi,
   blame lands on the sleeper in the last clause).

Gate: 1 to 160 characters in /output/entry.txt.
"""

import os

# Revised after first draft: "negotiated" gained the exact
# words he said, so the alibi ends on his own dialogue.
ENTRY = (
    "I held your head at the perfect angle for 9 extra minutes; "
    "the alarm rang 4 times and you told it 'five more', not me."
)


def validate(text):
    assert 1 <= len(text) <= 160, len(text)
    assert "9 extra minutes" in text and "4 times" in text


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()
