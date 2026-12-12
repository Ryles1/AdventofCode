import sys
from collections import Counter
from pathlib import Path

COLORS = "roygbv"

def distance(pos, color):
    """Steps from the waypoint at index `pos` to the next waypoint of `color`."""
    return (COLORS.index(color) - pos - 1) % 6 + 1

def part1(program):
    pos, total = 0, 0  # the robot starts at a red waypoint
    for color in program:
        total += distance(pos, color)
        pos = COLORS.index(color)
    return total

def part2(program):
    counts = Counter(program)
    order, pos = [], 0
    for _ in program:
        # Greedily take the remaining color that moves the robot furthest.
        color = max((c for c in COLORS if counts[c]), key=lambda c: distance(pos, c))
        counts[color] -= 1
        order.append(color)
        pos = COLORS.index(color)
    return part1("".join(order))

if __name__ == "__main__":
    filename = './2026/input/day2.txt'
    program = Path(filename).read_text().strip()
    print("Part 1:", part1(program))
    print("Part 2:", part2(program))