"""Write the one-line midnight pillow text to /output/entry.txt."""

import os

TEXT = (
    "Midnight update: you have flipped me 9 times, so the cool side "
    "has filed for custody of your left ear."
)
MAX_CHARS = 140


def main() -> None:
    assert "\n" not in TEXT
    assert TEXT == TEXT.strip() and TEXT.isascii()
    assert TEXT.endswith(".")
    assert 1 <= len(TEXT) <= MAX_CHARS
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
