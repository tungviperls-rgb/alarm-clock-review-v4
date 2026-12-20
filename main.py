"""Write the one-line alarm clock review entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Set for dawn, it woke the rooster next door at 4:50; "
    "Farmer Joe now charges me two eggs for overtime."
)
MAX_BYTES = 135
MAX_CHARS = 135


def main() -> None:
    byte_count = len(ENTRY.encode("utf-8"))
    char_count = len(ENTRY)
    assert byte_count <= MAX_BYTES, f"entry is {byte_count} bytes (max {MAX_BYTES})"
    assert char_count <= MAX_CHARS, f"entry is {char_count} chars (max {MAX_CHARS})"
    assert "\n" not in ENTRY, "entry must be a single line"

    try:
        output_path = Path("/output/entry.txt")
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        output_path = Path("output/entry.txt")
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(ENTRY + "\n", encoding="utf-8")

    # Read the file back so a silent partial write cannot pass as success.
    written = output_path.read_text(encoding="utf-8")
    assert written == ENTRY + "\n", f"unexpected file content: {written!r}"

    print(ENTRY)
    print(f"{byte_count} bytes, {char_count} characters -> {output_path}")


if __name__ == "__main__":
    main()
