import os

LINE = "The typo said 'pubic' instead of 'public' and tab 23 is the HR policy on exactly this, which I have now read twice — tab 23 has now read me once."


def _validate_entry(text):
    if not text or text.strip() == "":
        raise ValueError("entry text must be a single non-blank line of 1-200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single non-blank line of 1-200 characters")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry text must be a single non-blank line of 1-200 characters")


def _write_entry(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


def main():
    _validate_entry(LINE)
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    path = os.path.join(out_dir, "entry.txt")
    try:
        _write_entry(path, LINE)
    except OSError:
        path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "entry.txt"
        )
        _write_entry(path, LINE)


if __name__ == "__main__":
    main()
