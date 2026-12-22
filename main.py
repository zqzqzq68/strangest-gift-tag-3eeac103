"""Write one original, very strange Christmas gift-tag line."""

import os


TAG_LINE = (
    "To the one who hears the tree hum: inside is last Tuesday, "
    "gift-wrapped. Open after the reindeer blink twice."
)


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(TAG_LINE + "\n")


if __name__ == "__main__":
    main()
