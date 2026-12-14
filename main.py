import os

ENTRY_TEXT = "My AI assistant apologizes so confidently for hallucinating that I end up comforting it and doubting myself."


def validate(text):
    if not 1 <= len(text) <= 140:
        raise ValueError("Entry must contain 1 to 140 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line")
    if text != text.strip():
        raise ValueError("Entry must not have leading or trailing whitespace")
    if not text.endswith("."):
        raise ValueError("Entry must end with a period")


assert 1 <= len(ENTRY_TEXT) <= 140
validate(ENTRY_TEXT)

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as output_file:
    output_file.write(ENTRY_TEXT)
