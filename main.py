#!/usr/bin/env python3
"""Entry for make.fun bounty: The Funniest 2030 Prediction in One Line."""
import os

LINE = "By 2030 the robot barista knows your order, your mood and your dog's birthday, and still asks if you want room for milk."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
