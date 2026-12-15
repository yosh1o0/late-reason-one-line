"""Writes one funny reason for running late to /output/entry.txt."""

import os

LINE = (
    "Sorry, I'm late — I left twice: once without my keys, and once to check a stove I never turned on."
)


def main() -> None:
    target_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
