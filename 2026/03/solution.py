import sys
from collections import defaultdict


def parse_input():
    return {
        (r, c)
        for r, line in enumerate(sys.stdin)
        for c, ch in enumerate(line.strip())
        if ch == "#"
    }


def part1(points):
    by_row = defaultdict(list)
    for r, c in points:
        by_row[r].append(c)

    count = 0
    for r, c in points:
        for c1 in by_row[r]:
            if c1 >= c:
                continue

            top = r - (c - c1)
            if (top, c1) in points and (top, c) in points:
                count += 1

    return count


def part2(points):
    count = 0
    for r, c in points:
        for r1, c1 in points:
            if r1 > r or c1 >= c:
                continue

            dr, dc = r - r1, c - c1
            if (r - dc, c + dr) in points and (r1 - dc, c1 + dr) in points:
                count += 1

    return count


inp = parse_input()
print("part1:", part1(inp))
print("part2:", part2(inp))
