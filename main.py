#!/usr/bin/env python3
"""Write the one-line memecoin pitch: one memecoin plus one funny pitch line."""
import os

SENTENCE = "Moonwick ($MOWK): buy the top, sell the bottom, blame the dev, repeat — the only coin whose whitepaper is a screenshot of a green candle."

# The entry is the sentence itself, written exactly, with no trailing newline.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
