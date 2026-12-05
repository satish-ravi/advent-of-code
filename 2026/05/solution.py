import sys
from collections import deque


def parse_input():
    return [ins[1:-1] for ins in sys.stdin.readline().split()]


def apply_instruction(n, ins):
    if ins == 'oct':
        return int(format(n, 'o'))
    if ins == 'bksp':
        return n // 10
    if '->' in ins:
        src, tgt = ins.split('->')
        return int(str(n).replace(src, tgt))
    if ins.startswith('*'):
        return n * int(ins[1:])
    if ins.startswith('/'):
        return n // int(ins[1:])

    return n * 10 + int(ins)


def part1(instructions):
    current = {0}
    seen = set()

    for _ in range(3):
        current = {
            apply_instruction(n, ins)
            for n in current
            for ins in instructions
        }
        seen.update(current)

    return sum(seen)


def part2(instructions):
    seen = {0}
    queue = deque([0])

    while queue:
        cur = queue.popleft()

        for ins in instructions:
            n = apply_instruction(cur, ins)
            if n < 10000 and n not in seen:
                seen.add(n)
                queue.append(n)

    return sum(seen)


inp = parse_input()
print('part1:', part1(inp))
print('part2:', part2(inp))
