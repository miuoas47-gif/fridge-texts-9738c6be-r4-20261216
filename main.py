import os

TEXT = "u up? the leftovers started a group chat without you. the chicken dressed up again, spinach gave up, and rice said: 'you only visit when you're drunk.'"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
