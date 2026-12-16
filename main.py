"""The Printer's Defence: one first-person excuse line from the printer."""

import os

LINE = (
    "In my defence, you fed me final_FINAL_v9 five minutes before "
    "the deadline — I kept page 14 as evidence."
)


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text of 1 to 200 characters."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if not encodable


def main():
    check_gate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    payload = LINE + "\n"
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(payload)
    os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        if f.read() != payload:
            raise RuntimeError("written entry does not match the line")


if __name__ == "__main__":
    main()
