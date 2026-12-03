import sys
from collections import defaultdict

inp = list(l.strip() for l in sys.stdin.readlines())

def part1(inp):
    R, C = len(inp), len(inp[0])

    by_row = defaultdict(set)
    all_items = set()
    ans = 0

    for r in range(R):
        for c in range(C):
            if inp[r][c] == '#':
                for c1 in by_row[r]:
                    r1 = r - (c - c1)
                    if (r1, c1) in all_items and (r1, c) in all_items:
                        ans += 1
                all_items.add((r, c))
                by_row[r].add(c)
    return ans

def part2(inp):
    R, C = len(inp), len(inp[0])
    
    all_items = set()
    ans = 0

    for r in range(R):
        for c in range(C):
            if inp[r][c] == '#':
                for (r1, c1) in all_items:
                    if c1 >= c:
                        continue
                    dr = r - r1
                    dc = c - c1
                    r2, c2 = r - dc, c + dr
                    r3, c3 = r1 - dc, c1 + dr
                    if (r2, c2) in all_items and (r3, c3) in all_items:
                        ans += 1
                all_items.add((r, c))

    return ans

print('part1:', part1(inp))
print('part2:', part2(inp))
