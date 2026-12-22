import os

LINE = (
    "I composed the perfect reply in my head, felt the relief of sending "
    "it, and my brain filed you under 'handled' — those blue ticks are "
    "just the receipt for a conversation only I attended."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
