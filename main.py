"""Monstera's quarterly performance review of its caretaker.

The plant speaks as an employee filing a formal review: it grades the
human on watering, light and general reliability, then assigns stars.
The whole entry is a single line, at most 199 characters, written to
/output/entry.txt for the make.fun houseplant-review bounty.
"""

import os

MAX_CHARS = 199


def build_review() -> str:
    """Assemble the review from its graded observations."""
    plant = "Monstera"
    period = "Q4"
    watering = "waters me like he's apologising"
    light = "moves me for 'better light' weekly"
    shock = "then acts shocked when I drop a leaf"
    stars = "Two stars \u2014 one for the window, none for him"
    return (
        f"Performance review, {period}: {watering}, {light}, "
        f"{shock}. {stars}."
    )


def check_economy(line: str) -> None:
    """Every word earns its place: no doubled spaces, no repeated word."""
    if "  " in line:
        raise ValueError("review has a doubled space")
    words = [w.strip(".,:;'\"").lower() for w in line.split()]
    seen = set()
    for word in words:
        if word in seen and word not in {"a", "the", "for", "me", "i"}:
            raise ValueError(f"review repeats the word {word!r}")
        seen.add(word)


def validate(line: str) -> int:
    """The gate accepts UTF-8 text of 1 to 199 characters, not blank."""
    text = line.strip()
    if not text:
        raise ValueError("review is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"review is {len(text)} chars, over {MAX_CHARS}")
    if text != line:
        raise ValueError("review has leading or trailing whitespace")
    check_economy(text)
    return len(text)


def main() -> None:
    line = build_review()
    chars = validate(line)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {chars}-character review to /output/entry.txt")


if __name__ == "__main__":
    main()
