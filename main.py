"""One-Star Reviews of Planet Earth: the planet, rated honestly."""

import os

ENTRY = "One star. The weather has no undo button, the wifi drops in the mountains, and the locals keep charging rent for simply existing."

assert ENTRY.strip() and len(ENTRY) <= 160

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
