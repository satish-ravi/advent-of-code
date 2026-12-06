import sys
from collections import defaultdict

inp = list(l.strip() for l in sys.stdin.readlines())

def build_connections(inp):
    connections = defaultdict(set)
    for line in inp:
        node, conns = line.split('-')
        for conn in conns.split(','):
            connections[node].add(conn)
            connections[conn].add(node)
    return connections

def build_grid(inp):
    connections = build_connections(inp)
    corners = [node for node in connections if len(connections[node]) == 2]
    edges = [node for node in connections if len(connections[node]) == 3]
    N = int(len(connections) ** 0.5)
    first = corners[0]
    first_conn = list(connections[corners[0]])
    grid = {(0,0): first, (0,1): first_conn[0], (1,0): first_conn[1]}
    assigned = {first, first_conn[0], first_conn[1]}

    def find_connected_edge(node):
        candidate = [c for c in edges + corners if node in connections[c] and c not in assigned]
        assert len(candidate) == 1, f"{node}, {candidate}"
        return candidate[0]

    def find_connected_node(top, left):
        conn = [c for c in connections[top].intersection(connections[left]) if c not in assigned]
        assert len(conn) == 1, f"{top}, {left}, {conn}"
        return conn[0]

    def get_node(r, c):
        if r < 0 or c < 0:
            return None
        if (r, c) not in grid:
            top = get_node(r - 1, c)
            left = get_node(r, c - 1)

            if top == None:
                grid[(r, c)] = find_connected_edge(left)
            elif left == None:
                grid[(r, c)] = find_connected_edge(top)
            else:
                grid[(r, c)] = find_connected_node(top, left)
            assigned.add(grid[(r, c)])

        return grid[(r, c)]

    get_node(N-1, N-1)
    
    return grid, N

def part1(inp):
    grid, N = build_grid(inp)
    return grid[(N//2, N//2)]


def part2(inp):
    COORDS = {
        '1': (47, 30),
        '2': (29, 59),
        '3': (56, 35),
    }
    DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]

    grid, N = build_grid(inp)
    reverse_grid = {val: key for key, val in grid.items()}

    def swap(r, c):
        return (c, r)

    def reverse_row(r, c):
        return (N - r, c)

    def reverse_col(r, c):
        return (r, N - c)

    def apply_orientation(i, r, c):
        if i & 1:
            r, c = swap(r, c)
        if i & 2:
            r, c = reverse_row(r, c)
        if i & 4:
            r, c = reverse_col(r, c)
        return r, c

    for i in range(8):
        deltas = set()
        for item, (fr, fc) in COORDS.items():
            r, c = reverse_grid[item]
            r, c = apply_orientation(i, r, c)
            deltas.add((fr - r, fc - c))
        if len(deltas) == 1:
            r, c = reverse_grid['2026']
            r, c = apply_orientation(i, r, c)
            dr, dc = list(deltas)[0]
            return f'{r+dr},{c+dc}'


print('part1:', part1(inp))
print('part2:', part2(inp))
