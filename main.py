import os

# The mosquito's alibi: time, room detail, bite spot, one reversal.
LINE = "3:16, left slipper: I bit your big toe. You put your foot in my foyer."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
