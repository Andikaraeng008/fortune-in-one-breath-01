import os

# One-sentence fortune cookie wisdom for a person living in 2026.
LINE = "Speed is free in 2026, so spend your slowness where it matters most."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
