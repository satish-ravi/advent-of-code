import sys
from math import isqrt

inp = list(l.strip() for l in sys.stdin.readlines())

def parse_input(inp):
    seed, start, length = [line.split(': ')[1] for line in inp]
    return seed, int(start), int(length)

def part1(inp):
    seed, start, length = parse_input(inp)

    cur = seed
    step = 1
    while len(cur) < start + length:
        cur = cur + cur[step-1:2*step-1][::-1]
        step += 1

    return cur[start-1:start-1 + length]

def part2(inp):
    seed, start, length = parse_input(inp)
    bl = len(seed)

    start += 100000000000000

    def find_at(i):
        if i <= bl:
            return seed[i - 1]
        n = (isqrt(8 * (i - bl) + 1) - 1) // 2
        if n * (n + 1) // 2 < i - bl:
            n += 1

        prev_len = bl + (n - 1) * n // 2
        return find_at(n - 1 + n - (i - prev_len) + 1)
    ans = ''
    for i in range(start, start + length):
        ans += find_at(i)
    return ans

print('part1:', part1(inp))
print('part2:', part2(inp))
