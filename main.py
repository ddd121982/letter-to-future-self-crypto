import os

# A letter to the future self about one crypto lesson: never let a stranger's panic set your price.
TEXT = "Dear future me — remember the night you sold at the bottom because everyone on the timeline was screaming? You did not lose money that night; you paid tuition. The lesson is not 'never sell.' It is this: never let a stranger's panic set your price. Next time the chart bleeds red, close the app, make tea, sleep on it, and ask what changed about the thing itself — not about the noise. If nothing changed, neither should you. — Past you, who already paid for this lesson once."

def main():
    # The gate requires 1 to 500 characters, not only whitespace.
    text = TEXT.strip()
    assert 1 <= len(text) <= 500, f"text must be 1-500 chars, got {len(text)}"
    out_path = "/output/entry.txt"
    # For local testing, fall back to ./output/entry.txt if /output is not writable
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)

if __name__ == "__main__":
    main()
