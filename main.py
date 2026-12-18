"""Cat resignation entry: the dog got promoted, the cat got a cucumber."""

import os

ENTRY = "Dear household, I resign as 5 a.m. alarm and lap warmer after this nap: the dog got promoted to 'good boy', I got a cucumber."
CAP = 200


def main():
    assert len(ENTRY) <= CAP, f"entry {len(ENTRY)} chars exceeds cap {CAP}"
    assert len(ENTRY.split()) <= 25, f"entry {len(ENTRY.split())} words exceeds 25"
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
