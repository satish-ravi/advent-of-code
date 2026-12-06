import sys
from collections import defaultdict
from math import isqrt

COORDS = {
    '1': (47, 30),
    '2': (29, 59),
    '3': (56, 35),
}


def parse_input():
    connections = defaultdict(set)

    for line in sys.stdin:
        node, conns = line.strip().split('-')
        for conn in conns.split(','):
            connections[node].add(conn)
            connections[conn].add(node)

    return connections


def build_grid(connections):
    n = isqrt(len(connections))
    corners = {node for node, adj in connections.items() if len(adj) == 2}
    boundary = {node for node, adj in connections.items() if len(adj) < 4}

    first = next(iter(corners))
    right, down = connections[first]

    grid = {
        (0, 0): first,
        (0, 1): right,
        (1, 0): down,
    }
    assigned = set(grid.values())

    for r in range(n):
        for c in range(n):
            if (r, c) in grid:
                continue

            if r == 0:
                candidates = connections[grid[r, c - 1]] & boundary
            elif c == 0:
                candidates = connections[grid[r - 1, c]] & boundary
            else:
                candidates = (
                    connections[grid[r - 1, c]]
                    & connections[grid[r, c - 1]]
                )

            node, = candidates - assigned
            grid[r, c] = node
            assigned.add(node)

    return grid, n


def orient(r, c, n, i):
    if i & 1:
        r, c = c, r
    if i & 2:
        r = n - 1 - r
    if i & 4:
        c = n - 1 - c

    return r, c


def part1(grid, n):
    return grid[n // 2, n // 2]


def part2(grid, n):
    reverse = {node: pos for pos, node in grid.items()}

    for i in range(8):
        deltas = set()

        for node, (fr, fc) in COORDS.items():
            r, c = orient(*reverse[node], n, i)
            deltas.add((fr - r, fc - c))

        if len(deltas) == 1:
            (dr, dc), = deltas
            r, c = orient(*reverse['2026'], n, i)
            return f'{r + dr},{c + dc}'


connections = parse_input()
grid, n = build_grid(connections)

print('part1:', part1(grid, n))
print('part2:', part2(grid, n))
