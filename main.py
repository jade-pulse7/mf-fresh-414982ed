import os

TEXT = "Gus \u2014 nineteen customers owe you $6,300. I'll recover it for 15% of what actually lands, none upfront. You keep every late fee, and I'm starting with the one who's been 'about to pay' since March."


def write_line(out_dir, text):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_line(out_dir, TEXT)


if __name__ == "__main__":
    main()
