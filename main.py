"""Two Drops Left: The Passive-Aggressive Coffee Machine Note.

Writes one family-friendly, passive-aggressive one-line note to
/output/entry.txt (falling back to ./entry.txt when /output is absent),
the kind a coworker would tape to a shared coffee machine after finding
two drops left in the pot.

The note lands in three beats: a mock-grateful thank-you for the "bold
new serving size", the teaspoon punchline, then a polite sting -- next
time leave the pot empty, because at least that would be honest.

Pure stdlib, deterministic, no network. The note is a single line of
at most 180 characters, as the competition gate requires.
"""

import os

NOTE = (
    "Thank you to whoever left exactly two drops in the pot \u2014 "
    "a bold new serving size. I drank them with a teaspoon and felt "
    "so full. Next time, leave it empty \u2014 that's honest."
)


def main() -> None:
    os.umask(0o022)
    text = NOTE.strip()
    assert 1 <= len(text) <= 180, "note must be 1-180 characters"
    assert text.strip(), "note must not be only whitespace"
    assert "\n" not in text, "note must be a single line"
    for out_dir in ("/output", "."):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(text + "\n")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or .")


if __name__ == "__main__":
    main()
