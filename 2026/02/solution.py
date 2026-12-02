import sys

ORDER = "roygbv"
N = len(ORDER)


def parse_input():
    return sys.stdin.readline().strip()


def distance(colors):
    cur = 0
    ans = 0

    for ch in colors:
        new = ORDER.index(ch)
        ans += (new - cur) % N or N
        cur = new

    return ans


def part1(inp):
    return distance(inp)


def part2(inp):
    unique = set(inp)
    best = [ch for ch in "rvbgyo" if ch in unique]

    return distance(best) + (len(inp) - len(unique)) * N


inp = parse_input()
print('part1:', part1(inp))
print('part2:', part2(inp))
