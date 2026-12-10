"""Letter to Your Future Self: One Crypto Lesson.

The entry program writes a short letter to /output/entry.txt: one crypto
lesson, learned the expensive way, for the future self to hold on to.
"""

import os

LETTER = (
    "Dear future me — remember the night you sold at the bottom because "
    "everyone on the timeline was screaming? You did not lose money that "
    "night; you paid tuition. The lesson is not 'never sell.' It is this: "
    "never let a stranger's panic set your price. Next time the chart "
    "bleeds red, close the app, make tea, sleep on it first, and ask what "
    "changed about the thing itself — not about the noise. If nothing "
    "changed, neither should you. — Past you, who already paid for this "
    "lesson once."
)


def write_letter() -> str:
    """Return the letter, checking it fits the gate (1-500 chars)."""
    text = LETTER.strip()
    if not 1 <= len(text) <= 500:
        raise ValueError(f"letter must be 1-500 chars, got {len(text)}")
    return text


def main() -> None:
    text = write_letter()
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local runs may not be able to write /output; use ./output instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
