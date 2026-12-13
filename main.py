import os

# BTC is near $47,700 after failing to hold $50,000 on Dec. 10.
LINE = (
    "Bitcoin closes Friday, Dec. 18 at $46,850: the failed $50,000 reclaim "
    "left trapped supply overhead, and thin year-end books will not absorb it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
