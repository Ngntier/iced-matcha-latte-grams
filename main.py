import os

# A small recipe, weighed rather than guessed.
OPENING = "Whisk 4g ceremonial matcha with 35g water at 75°C until glossy, no dry pockets."
SWEETEN = "Stir in 10g honey until it disappears."
LAYER = "Fill a glass with ice, pour in 170g cold milk, then float the matcha slowly over the top for clean green layers."
TIP = "Tip: stay at 75°C — boiling water scorches matcha bitter, while 75°C keeps it sweet and vivid."


def build_entry():
    pieces = [OPENING, SWEETEN, LAYER, TIP]
    return "\n".join(pieces) + "\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(build_entry())


if __name__ == "__main__":
    main()
