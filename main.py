"""Deterministic make.fun entry: writes one status line to /output/entry.txt."""
import os

ENTRY = 'Deploying on Friday means production gets two unsupervised days with brand-new code. TGIF.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
