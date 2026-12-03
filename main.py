"""Fridge Raid Breakfast: The $5 Student Recipe — a 10-minute, high-protein breakfast."""

import os

ENTRY = """The 5-Minute Fridge-Raid Power Bowl (~32g protein)
Ingredients: 2 eggs, 150g Greek yogurt, 40g oats, 1 slice bread, 1 tomato, salt.
1. Microwave oats with 80ml water for 90 seconds, then stir in the yogurt.
2. Fry the eggs sunny-side up in one pan, 2 minutes, pinch of salt.
3. Toast the bread and slice the tomato on top.
4. Eat the eggs over the oats; the runny yolk does the saucing.
Protein: 2 eggs 12g + yogurt 15g + oats 5g = ~32g per serving. Cost: under $1.50, one pan, zero skill required."""
LIMIT = 1000


def run():
    text = ENTRY.strip()
    assert text and len(text) <= LIMIT, "entry must be 1-%d chars, got %d" % (LIMIT, len(text))
    assert "Protein" in text and "1." in text, "entry must carry a name, steps and protein"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    run()
