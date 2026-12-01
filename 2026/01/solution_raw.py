import sys
from collections import defaultdict

inp = list(l.strip() for l in sys.stdin.readlines())
occ = defaultdict(int)
for line in inp:
    occ[int(line)] += 1


def part1(inp):
    top = sorted(occ.items(), key=lambda item: -item[1])

    return top[0][0] * top[1][0] * top[2][0]


def part2(inp):
    top = sorted(occ.items(), key=lambda item: item[1])

    return top[0][0] * top[1][0] * top[2][0]

print('part1:', part1(inp))
print('part2:', part2(inp))
