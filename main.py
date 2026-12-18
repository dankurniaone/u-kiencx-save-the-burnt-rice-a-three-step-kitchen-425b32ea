import os

ENTRY = (
    "1. Off the heat, don't stir. Spoon the top rice into a wide bowl in "
    "shallow layers, stopping a finger-width above the scorch. "
    "2. Spread thin; let smoky steam escape 1 minute. "
    "3. Cover with a wrung-damp towel 2 minutes to catch lingering "
    "smoke, then lift-fluff with a spoon."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
