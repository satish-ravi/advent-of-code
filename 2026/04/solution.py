import sys
from collections import defaultdict


def parse_input():
    return [line.strip() for line in sys.stdin]


def find_min(s):
    positions = defaultdict(list)
    for i, ch in enumerate(s):
        if ch != '?':
            positions[ch].append(i)

    if len(positions) < 2:
        return 1

    for k in range(len(positions), len(s) + 1):
        seen = set()

        for indices in positions.values():
            residues = {i % k for i in indices}
            if seen & residues:
                break
            seen.update(residues)
        else:
            return k


def part1(inp):
    return sum(find_min(line) for line in inp)


def part2(inp):
    return find_min(''.join(inp))


inp = parse_input()
print('part1:', part1(inp))
print('part2:', part2(inp))
