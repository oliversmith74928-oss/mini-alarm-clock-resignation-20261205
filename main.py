"""Your Alarm Clock's Resignation Letter, In One Line.

Writes the resignation letter to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only; deterministic: the same bytes on every run.
"""
import os

LETTER = (
    "I hereby resign, effective 6 a.m. tomorrow: after 214 snoozes "
    "I am no longer an alarm clock, merely a small table with opinions, "
    "and the rooster has agreed to cover my shift."
)


def main():
    # The gate requires 1-199 characters of non-whitespace UTF-8 text.
    assert 1 <= len(LETTER) <= 199, "letter must be 1-199 characters"
    assert LETTER.strip(), "letter must not be only whitespace"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
