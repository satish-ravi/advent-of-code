import sys
from math import isqrt

OFFSET = 10**14


def parse_input():
    seed, start, length = (
        line.strip().split(': ')[1] for line in sys.stdin
    )
    return seed, int(start), int(length)


def triangular(n):
    return n * (n + 1) // 2


def find_iteration(t):
    n = (isqrt(8 * t + 1) - 1) // 2
    return n + (triangular(n) < t)


def part1(inp):
    seed, start, length = inp
    cur = seed
    step = 1

    while len(cur) < start + length - 1:
        cur += cur[2 * step - 2:step - 2:-1]
        step += 1

    return cur[start - 1:start - 1 + length]


def find_at(seed, i):
    base = len(seed)

    while i > base:
        n = find_iteration(i - base)
        prev_len = base + triangular(n - 1)
        pos = i - prev_len
        i = 2 * n - pos

    return seed[i - 1]


def part2(inp):
    seed, start, length = inp
    start += OFFSET

    return ''.join(
        find_at(seed, i)
        for i in range(start, start + length)
    )


inp = parse_input()
print('part1:', part1(inp))
print('part2:', part2(inp))
