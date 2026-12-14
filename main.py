"""Entry for The Funniest One-Line Late Excuse (make.fun).

Writes one single-sentence excuse to /output/entry.txt.
Deterministic, no network, no arguments.
"""
import os

ENTRY = (
    "Sorry I'm late \u2014 the self-checkout accused me of stealing a banana, "
    "a manager named Deb held a trial, and the banana was found innocent at 8:40."
)


def main():
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
