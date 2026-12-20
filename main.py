"""Write the one-sentence Wi-Fi outage backup plan to /output/entry.txt."""

import os

SENTENCE = (
    "When the Wi-Fi dies, I'll finally read the terms and conditions "
    "I agreed to years ago, out loud, to check if entertaining the "
    "whole house was hiding in the small print."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
