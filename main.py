import os

LINE = "When the Wi-Fi dies, I'll finally read the terms and conditions I agreed to years ago, out loud, to check if entertaining the whole house was hiding in the small print."


def validate(line):
    if not isinstance(line, str):
        raise ValueError("line must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 240:
        raise ValueError("line must be 1-240 characters")
    if not line.strip():
        raise ValueError("line must not be whitespace only")
    if os.path.exists("/output") and not os.path.isdir("/output"):
        raise ValueError("/output exists and is not a directory")


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
