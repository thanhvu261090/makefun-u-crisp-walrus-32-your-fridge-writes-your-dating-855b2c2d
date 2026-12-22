import os

ENTRY = (
    "Emotionally available, unlike the spinach. He keeps three mustards, "
    "one mystery container from March, and zero plans to change — swipe "
    "right if you can commit harder than his leftovers."
)


def main():
    # Write the one-line dating profile the fridge would post.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
