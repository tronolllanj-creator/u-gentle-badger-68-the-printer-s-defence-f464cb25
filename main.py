"""The Printer Defence.

Writes the printer's excuse to /output/entry.txt.
"""
import os

LINE = 'You panic, I panic; only my panic manifests as fusing forty pages into one indestructible brick.'


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    assert 1 <= len(LINE) <= 200


if __name__ == "__main__":
    main()
