"""Entry for make.fun's "The One-Liner Room: Funniest Programmer Joke" bounty.

The program writes a one-line programmer joke to /output/entry.txt.
"""

import os

ENTRY = "I named a variable 'final_final_v2' because 'final' was already taken by my lies."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The file holds exactly the winning line, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
