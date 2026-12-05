import sys
from collections import defaultdict

inp = list(l.strip() for l in sys.stdin.readlines())

def find_min(s):
    required_by_pos = defaultdict(list)
    for i, ch in enumerate(s):
        if ch != '?':
            required_by_pos[ch].append(i)
    if len(required_by_pos.keys()) < 2:
        return 1

    cur = len(required_by_pos.keys())
    while True:
        possible_pos = []
        for ch, pos in required_by_pos.items():
            possible_pos.extend(set(p % cur for p in pos))
        if len(possible_pos) == len(set(possible_pos)):
            break
        cur += 1

    return cur

def part1(inp):
    ans = 0
    for line in inp:
        ans += find_min(line)
    return ans

def part2(inp):
    chars = ''
    for line in inp:
        chars += line
    return find_min(chars)

print('part1:', part1(inp))
print('part2:', part2(inp))
