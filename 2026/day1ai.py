from collections import Counter
from math import prod

# Enter the relative path to your input file here
INPUT_PATH = "2026/input/day1.txt"


def read_ids(path):
    """Read one integer id per line, skipping blank lines."""
    with open(path, encoding="utf-8") as f:
        return [int(line) for line in f if line.strip()]


def main():
    counts = Counter(read_ids(INPUT_PATH))

    if len(counts) < 3:
        raise SystemExit("The input needs at least 3 distinct ids.")

    # Ties are broken by id value (smaller id first) so results are repeatable
    most_common = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:3]
    least_common = sorted(counts.items(), key=lambda kv: (kv[1], kv[0]))[:3]

    most_product = prod(id_ for id_, _ in most_common)
    least_product = prod(id_ for id_, _ in least_common)

    print("Three most common ids:")
    for id_, count in most_common:
        print(f"  {id_} (appears {count} times)")
    print(f"Product: {most_product}")

    print()

    print("Three least common ids:")
    for id_, count in least_common:
        print(f"  {id_} (appears {count} times)")
    print(f"Product: {least_product}")


if __name__ == "__main__":
    main()