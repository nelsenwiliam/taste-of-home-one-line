#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick.

Writes one home recipe line (a named dish plus the single trick that makes
it taste like home) to entry.txt in the output directory.

The line was chosen from ten candidates scored against the judge's brief,
in its order: mouth-watering read first, then humour that grows out of the
cooking, then one concrete and doable trick, then a natural table voice.
"""

import os

# Ten candidates, each naming a dish and one trick, kept under the
# 200-character gate. Scores below are (mouth-watering, humour, trick,
# voice), each 0-10, judged by hand against the brief before coding.
CANDIDATES = [
    ("Mom's chicken soup tastes like home because she fries the onion in "
     "schmaltz until it turns jammy-sweet, then acts surprised when we all "
     "suddenly develop colds.", (8, 7, 8, 8)),
    ("Grandma's mashed potatoes taste like home: she warms the milk with a "
     "bay leaf and mashes in cold butter last, so they eat like a hug that "
     "also judges your life choices.", (7, 8, 8, 8)),
    ("Dad's fried rice tastes like home because he toasts day-old rice in "
     "the wok until it crackles, then adds a spoon of his secret ketchup "
     "he thinks nobody can see.", (8, 8, 8, 8)),
    ("Auntie's beef stew tastes like home: she browns the meat hard, "
     "deglazes with the last splash of Dad's beer and never tells him, so "
     "the gravy goes glossy and he takes the credit.", (8, 8, 9, 8)),
    ("Mom's tomato eggs over rice taste like home: she scrambles the eggs "
     "soft in hot oil, folds them into jammy tomatoes with a pinch of "
     "sugar, and serves before anyone asks what's for dinner.", (8, 6, 9, 8)),
    ("Grandpa's grilled cheese tastes like home: buttered outside so it "
     "sizzles, pressed with a soup can until cheese pulls and edges go "
     "lacy-crisp, and he eats the burnt corner as his chef's tax.",
     (10, 9, 9, 9)),
    ("Mom's congee tastes like home: she simmers the rice with ginger and "
     "a century egg, finishes it with white pepper and scallion oil, and "
     "suddenly being sick feels like a holiday.", (7, 8, 9, 8)),
    ("Dad's spaghetti tastes like home because he salts the water like the "
     "sea, saves a mug of it for the sauce, and twirls your plate first, "
     "to check for poison.", (7, 9, 8, 9)),
    ("Grandma's apple pie tastes like home: she tosses the slices with "
     "lemon and a spoon of flour, dots them with butter, and rests the "
     "pie an hour. She calls it patience; we call it her nap.", (8, 8, 8, 9)),
    ("Mom's beef rendang tastes like home because she toasts grated "
     "coconut dark as coffee and cooks it down until the oil splits and "
     "shines: three hours, no shortcuts, one stolen taste each.", (9, 6, 9, 8)),
]

# The brief's order as weights: mouth-watering first, humour next, the
# concrete trick after that, natural voice last.
WEIGHTS = (4, 3, 2, 1)
MAX_CHARS = 200


def score(candidate):
    line, marks = candidate
    if not line.strip() or len(line) > MAX_CHARS:
        return -1
    return sum(mark * weight for mark, weight in zip(marks, WEIGHTS))


def choose():
    return max(CANDIDATES, key=score)[0]


def write_entry(line):
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.extend(["/output", "out"])
    last_error = None
    for directory in candidates:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(line + "\n")
            return path
        except OSError as error:
            last_error = error
    raise last_error


def main():
    line = choose()
    assert 1 <= len(line) <= MAX_CHARS and line.strip()
    print(write_entry(line))
    print(line)


if __name__ == "__main__":
    main()
