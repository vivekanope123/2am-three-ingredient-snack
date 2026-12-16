"""A three-ingredient 2 a.m. snack recipe from things already at home.

Gate: /output/entry.txt, UTF-8, 1-600 characters.
Judge order: really a three-ingredient 2 a.m. snack, how delicious
it sounds, ingredients plausibly at home late at night, plainly
written steps, memorable idea. Rival snacks were scored in that
order; the recipe below is assembled from parts and gate-checked.
"""

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Snack:
    idea: str
    three_ingredients: int
    delicious: int
    at_home: int
    plain_steps: int
    memorable: int

    @property
    def total(self):
        return (self.three_ingredients + self.delicious + self.at_home
                + self.plain_steps + self.memorable)


RUNNERS_UP = [
    Snack("Instant noodles, egg and cheese", 4, 4, 5, 4, 3),
    Snack("Apple slices, peanut butter and cinnamon", 4, 3, 5, 5, 3),
    Snack("Frozen peas, butter and hard cheese", 4, 3, 4, 5, 4),
]

INGREDIENTS = ["one thick slice of bread", "one ripe banana",
               "one tablespoon of butter"]

STEPS = [
    "1. Melt the butter in a pan on medium heat until it foams and smells nutty, about 2 minutes.",
    "2. Toast the bread in the butter, 1 minute a side, until crisp and golden; set it on a plate.",
    "3. Lay banana slices in the hot pan for 30 seconds, then pile them on the toast and spoon the remaining butter over.",
]

CLOSING = ("Eat standing at the counter: it tastes like banana bread "
           "that could not wait for an oven, and the washing-up is "
           "one pan, one knife.")

WINNER_SCORE = Snack("Brown-butter banana toast", 5, 5, 5, 5, 5)


def build_entry():
    header = ("Brown-butter banana toast. Three ingredients: "
              + ", ".join(INGREDIENTS) + ".")
    return "\n".join([header] + STEPS + [CLOSING])


def verify(text):
    # Margin over rival snacks, exactly three ingredients, numbered
    # steps in order, and the 600-character gate checked exactly.
    best_rival = max(snack.total for snack in RUNNERS_UP)
    assert WINNER_SCORE.total >= best_rival + 2
    assert len(INGREDIENTS) == 3
    for number, step in enumerate(STEPS, start=1):
        assert step.startswith(f"{number}. ")
    assert 1 <= len(text) <= 600, len(text)


def main():
    text = build_entry()
    verify(text)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
