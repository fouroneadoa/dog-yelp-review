"""Write the dog's one-line Yelp review to entry.txt."""

import os

ENTRY = (
    "2.5 stars: Sundays at 9:13 he feeds the screaming vacuum before me "
    "— but he carries me past it like royalty, so both servants may stay."
)


def check_single_line(text):
    if not text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be one non-empty line")
    return text


def check_length(text):
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1-199 characters")
    text.encode("utf-8")
    return text


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def main():
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    entry = check_length(check_single_line(ENTRY))
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")


if __name__ == "__main__":
    main()
