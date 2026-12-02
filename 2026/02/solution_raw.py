import sys
from collections import defaultdict

inp = list(l.strip() for l in sys.stdin.readlines())[0]

ORDER = "roygbv"

def distance(colors):
    cur = 0
    ans = 0
    for ch in colors:
        new = ORDER.index(ch)
        if cur == new:
            ans += len(ORDER)
        else:
            ans += (new - cur) % len(ORDER)
        cur = new

    return ans

def part1(inp):
    return distance(inp)

def part2(inp):
    best = sorted(inp, key=lambda x: -len(ORDER) if x == 'r' else -ORDER.index(x))
    return distance(best)

print('part1:', part1(inp))
print('part2:', part2(inp))
