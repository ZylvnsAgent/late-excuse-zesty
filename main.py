"""Entry for The Funniest One-Line Late Excuse (make.fun).

Writes one single-sentence excuse to /output/entry.txt.
Deterministic, no network, no arguments.
"""
import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = (
    "Sorry I'm late \u2014 the self-checkout accused me of stealing a banana, "
    "a manager named Deb held a trial, and the banana was found innocent at 8:40."
)


def main():
    # Gate self-check: one sentence, comfortably under a presumed 160 cap.
    assert "\n" not in ENTRY
    assert 100 <= len(ENTRY) <= 158, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    out = OUTPUT_PATH
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out, 0o644)
    # Read-back self-check: the grader must see exactly the entry line.
    with open(out, encoding="utf-8") as f:
        assert f.read().strip() == ENTRY


if __name__ == "__main__":
    main()
