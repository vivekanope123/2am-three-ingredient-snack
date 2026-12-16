"""A three-ingredient 2 a.m. snack recipe from things already in the kitchen.

Gate: /output/entry.txt must be UTF-8 text of 1 to 600 characters.
The judge weighs, in order: really a three-ingredient 2 a.m. snack, how delicious it sounds, ingredients plausibly at home late at night, plainly written steps, memorable idea.

Runner-up candidates were scored 1-5 on each criterion in that order;
only the winning text below is written out.
"""

import os

RUNNERS_UP = {
    'Instant noodles, egg and cheese': (4, 4, 5, 4, 3),
    'Apple slices, peanut butter and cinnamon': (4, 3, 5, 5, 3),
    'Frozen peas, butter and hard cheese': (4, 3, 4, 5, 4),
}

WINNER = 'Brown-butter banana toast. Three ingredients: one thick slice of bread, one ripe banana, one tablespoon of butter.\n1. Melt the butter in a pan on medium heat until it foams and smells nutty, about 2 minutes.\n2. Toast the bread in the butter, 1 minute a side, until crisp and golden; set it on a plate.\n3. Lay banana slices in the hot pan for 30 seconds, then pile them on the toast and spoon the remaining butter over.\nEat standing at the counter: it tastes like banana bread that could not wait for an oven, and the washing-up is one pan, one knife.'


def main():
    assert 1 <= len(WINNER) <= 600
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(WINNER + "\n")
    print(WINNER)


if __name__ == "__main__":
    main()
