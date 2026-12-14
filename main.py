# Oversleeping excuse entry: democracy, but the blanket counts the votes.
# The 2 a.m. vote to rise at six was sincere. The recount was not.
import os
import stat

LINE = (
    "At 2 a.m. I voted to rise at six. At six my blanket demanded a "
    "recount, found three votes for nine, and certified them."
)
ENTRY_FILENAME = "entry.txt"
# Sealed gate: UTF-8 text, 1 to 120 characters. This line is 119.
MAX_CHARS = 120
assert 1 <= len(LINE) <= MAX_CHARS


def entry_path():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, ENTRY_FILENAME)


def main():
    # Deterministic by construction: the certified result never changes.
    path = entry_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(LINE)


if __name__ == "__main__":
    main()
