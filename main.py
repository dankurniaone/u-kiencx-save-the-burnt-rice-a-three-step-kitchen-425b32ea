"""Three steps to save the pale top layer of a scorched pot of rice."""

import os

ENTRY = (
    "1. Set pot in cold sink water, bread on rice, lid on 3 minutes, "
    "no stirring: scorch stops, bread soaks up smoke. "
    "2. Bin bread. Skim pale rice sideways into a bowl, leaving "
    "a finger over the black layer. "
    "3. Spread shallow, vent 1 minute, fluff gently: grains "
    "separate, not mushy."
)


def write_entry(folder):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


def main():
    folders = [os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
               "/output", "./output"]
    done = set()
    for folder in folders:
        if folder in done:
            continue
        done.add(folder)
        try:
            write_entry(folder)
        except OSError:
            pass


if __name__ == "__main__":
    main()
