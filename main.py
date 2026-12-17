"""Save the edible top layer of a scorched pot of rice in three steps."""

import os

STEPS = (
    "1. Heat off; pot on damp towel, lid ajar 2 min to vent smoke. "
    "Never stir.\n"
    "2. Spoon pale top rice loosely into wide bowl, stop an inch above "
    "the brown layer, leave dark bits.\n"
    "3. Spread shallow, lift-fluff, vent 2 min, rest under dry towel "
    "3 min to catch condensation. Serve."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(STEPS)


if __name__ == "__main__":
    main()
