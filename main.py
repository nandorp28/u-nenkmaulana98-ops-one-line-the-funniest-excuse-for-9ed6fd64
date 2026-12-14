import os

# One deadpan excuse: wrong name answered, bill inherited. Sting last.
LINE = "Sorry I'm late \u2014 the dentist called 'Derek' three times at 8:03, I answered, and I now owe $240 for his root canal."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
