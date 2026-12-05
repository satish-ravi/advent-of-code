import sys
from itertools import product
from collections import deque

inp = list(l.strip() for l in sys.stdin.readlines())

def apply_instruction(n, instruction):
    if instruction == 'oct':
        return int(oct(n)[2:])
    if instruction == 'bksp':
        return n//10
    if '->' in instruction:
        src, tgt = instruction.split('->')
        return int(str(n).replace(src, tgt))
    if instruction[0] == '*':
        return n * int(instruction[1:])
    if instruction[0] == '/':
        return n // int(instruction[1:])
    return n * 10 + int(instruction)

def part1(inp):
    instructions = [ins[1:-1] for ins in inp[0].split(' ')]

    perms = [p for r in range(1, 4) for p in product(instructions, repeat=r)]
    seen = set()

    for inst in perms:
        n = 0
        for ins in inst:
            n = apply_instruction(n, ins)
        seen.add(n)

    return sum(seen)


def part2(inp):
    instructions = [ins[1:-1] for ins in inp[0].split(' ')]

    seen = set([0])
    Q = deque([0])

    while Q:
        cur = Q.popleft()

        for ins in instructions:
            n = apply_instruction(cur, ins)
            if n not in seen and n < 10000:
                seen.add(n)
                Q.append(n)

    return sum(seen)


print('part1:', part1(inp))
print('part2:', part2(inp))
