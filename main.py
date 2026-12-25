"""One eerily plausible prediction about daily life in 2030.

School grading flips: visible human struggle becomes the
proof of authorship, so a flawless answer reads less like
brilliance and more like evidence that needs explaining.
"""

import os

# Two clauses: the new grading rule, then its consequence.
RULE = (
    "By 2030, homework will be graded on whether a human "
    "plausibly struggled with it"
)
CONSEQUENCE = "a perfect answer will need an alibi"

GATE_MAX = 180  # characters, English, safe for work


def prediction() -> str:
    text = f"{RULE} — {CONSEQUENCE}."
    assert text.isascii() or "—" in text
    if not 1 <= len(text) <= GATE_MAX:
        raise ValueError(f"line is {len(text)} chars, gate {GATE_MAX}")
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(prediction())


if __name__ == "__main__":
    main()
