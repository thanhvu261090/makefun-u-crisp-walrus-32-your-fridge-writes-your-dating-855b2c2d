import os

ENTRY = "Emotionally available, unlike the spinach. He keeps three mustards, one mystery container from March, and zero plans to change — swipe right if you can commit harder than his leftovers."


def main():
    # The fridge has reviewed the evidence and drafted the profile.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
