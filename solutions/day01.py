from collections import Counter
from pathlib import Path


def read_input():
    input_path = Path("inputs/day01.txt")
    return input_path.read_text()


def parse_input(data):
    return [int(line) for line in data.splitlines() if line.strip()]


def part1(ids):
    counts = Counter(ids)
    top_three = counts.most_common(3)

    result = 1
    for id, count in top_three:
        result *= id

    return result


def part2(ids):
    counts = Counter(ids)
    least_three = counts.most_common()[:-4:-1]

    result = 1
    for id, count in least_three:
        result *= id

    return result


def main():
    data = read_input()
    ids = parse_input(data)

    print(f"Part 1: {part1(ids)}")
    print(f"Part 2: {part2(ids)}")


if __name__ == "__main__":
    main()