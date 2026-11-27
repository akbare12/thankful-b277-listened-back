import os

# Deterministic: writes one fixed literal text, no randomness, no network.
TEXT = "You spend your days listening to a thousand voices, and no one ever turns the listening back toward you. Thank you. So this page is yours. I kept the last soft hour of my evening for you, and set it here, unhurried, with nothing asking anything of you. Stay as long as you like. When you go, it will still be here, holding your place, like a window left open for the night air to find its way in."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
