"""Midnight pantry rescue recipe card entry.

Writes one scannable recipe card to /output/entry.txt.
Deterministic, standard library only.
"""

import os

CARD_LINES = [
    "MIDNIGHT CHILLI-PEANUT NOODLES (1 cook, 12 min)",
    "Glossy, spicy, salty-sweet; no shop trip.",
    "",
    "YOU NEED",
    "100g spaghetti or any noodles, 1 tsp salt",
    "Sauce: 2 tbsp peanut butter, 1 tbsp soy sauce, 2 tsp vinegar",
    "or lemon, 1 tsp sugar/honey, 1-2 tsp chilli crisp/flakes,",
    "1 small grated garlic clove (or 1/4 tsp powder),",
    "1 tsp sesame oil (optional)",
    "Optional: handful frozen peas, 1 egg",
    "",
    "METHOD",
    "1. Boil noodles in well-salted water to 1 min shy of packet",
    "time; add peas for the last 2 min.",
    "2. Meanwhile whisk sauce in your eating bowl.",
    "3. Save 150ml noodle water, then drain. Whisk 4 tbsp into",
    "sauce until pourable, like double cream.",
    "4. Tip noodles into bowl; toss 30 sec, adding",
    "splashes of water until every strand shines.",
    "5. Taste: more vinegar if flat, sugar if harsh. Top with a",
    "fried egg if using; eat at once.",
    "",
    "PRO TIP: Add starchy water gradually, never all at once:",
    "it turns claggy peanut butter into clinging sauce",
    "instead of pooling below.",
]


def main() -> None:
    text = "\n".join(CARD_LINES) + "\n"
    assert 600 <= len(text) <= 950, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
