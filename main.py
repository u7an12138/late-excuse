"""One-line entry: the funniest excuse for being late.

Writes the excuse to /output/entry.txt for the make.fun harness.
"""

import os

LINE = (
    "Sorry I'm late — my alarm clock filed for unemployment, "
    "so I had to negotiate with the snooze button as its legal representative."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
