import sys
from collections import Counter
from math import prod


def parse_input():
    return Counter(map(int, sys.stdin))


def part1(occ):
    return prod(n for n, _ in occ.most_common(3))


def part2(occ):
    return prod(sorted(occ, key=occ.get)[:3])


inp = parse_input()
print('part1:', part1(inp))
print('part2:', part2(inp))
