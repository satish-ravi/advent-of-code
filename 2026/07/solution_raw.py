import sys
from dataclasses import dataclass
from collections import defaultdict, deque
from sympy import Symbol, linsolve

inp = list(l.strip() for l in sys.stdin.readlines())

@dataclass
class Point:
    x: int
    y: int

    @classmethod
    def from_str(cls, s: str):
        x, y = map(int, s.split(','))
        return Point(x, y)

    def __repr__(self):
        return f'{self.x},{self.y}'

    def add(self, other: Point) -> Point:
        return Point(self.x + other.x, self.y + other.y)

    def negate(self) -> Point:
        return Point(-self.x, -self.y)

    def between(self, other: Point) -> Point:
        return Point((self.x + other.x) // 2, (self.y + other.y) // 2)

    def other_end(self, end: Point) -> Point:
        return Point((2 * self.x - end.x, 2 * self.y - end.y))

def parse_inp(inp):
    locations = {}
    for line in inp:
        item, *rest = line.split(' ')
        if 'at' in line:
            locations[item] = ('AT', Point.from_str(rest[-1]))
        elif 'from' in line:
            locations[item] = ('FROM', rest[-1], Point.from_str(rest[1]))
        elif 'between' in line:
            locations[item] = ('BW', rest[2], rest[-1])
        else:
            raise Exception(f'Unparsable: {line}')
    return locations

def part1(inp):
    locations = parse_inp(inp)

    def get_location(item):
        loc = locations[item]
        match loc[0]:
            case 'AT':
                return loc[1]
            case 'FROM':
                other = get_location(loc[1])
                computed_loc = other.add(loc[2])
                locations[item] = ('AT', computed_loc)
                return computed_loc
            case 'BW':
                p1, p2 = get_location(loc[1]), get_location(loc[2])
                computed_loc = p1.between(p2)
                locations[item] = ('AT', computed_loc)
                return computed_loc
        raise Exception(f'invalid {loc}')

    return get_location('SHOVEL')


def _alt_part1(inp):
    locations = parse_inp(inp)
    
    connections = defaultdict(list)
    known = {}

    for item, loc in locations.items():
        match loc[0]: 
            case 'FROM':
                connections[loc[1]].append(('FROM', item, loc[2]))
                connections[item].append(('FROM', loc[1], loc[2].negate()))
            case 'AT':
                known[item] = loc[1]
            case 'BW':
                connections[item].append(loc)
                connections[loc[1]].append(('END', item, loc[2]))
                connections[loc[2]].append(('END', item, loc[1]))

    Q = deque(known.keys())

    while Q:
        cur = Q.popleft()

        for op, *rest in connections[cur]:
            match op:
                case 'FROM':
                    item, distance = rest
                    if item in known:
                        continue
                    known[item] = known[cur].add(distance)
                    Q.append(item)
                case 'BW':
                    end1, end2 = rest
                    if (end1 in known) ^ (end2 in known):
                        if end1 in known:
                            known[end2] = known[cur].other_end(known[end1])
                            Q.append(end2)
                        else:
                            known[end1] = known[cur].other_end(known[end2])
                            Q.append(end1)
                case 'END':
                    middle, other_end = rest
                    if (other_end in known) ^ (middle in known):
                        if middle in known:
                            known[other_end] = known[middle].other_end(known[cur])
                            Q.append(other_end)
                        else:
                            known[middle] = known[cur].between(known[other_end])
                            Q.append(middle)

    
    return known['SYMBOL']

def part2(inp):
    SOLVE_FOR = 'X'
    x_equations, y_equations = [], []
    variables = set()

    for line in inp:
        item, *rest = line.split(' ')
        if 'at' in line:
            p = Point.from_str(rest[-1])
            x_equations.append(Symbol(item) - p.x)
            y_equations.append(Symbol(item) - p.y)
        elif 'from' in line:
            d = Point.from_str(rest[1])
            variables.add(rest[-1])
            x_equations.append(Symbol(item) - d.x - Symbol(rest[-1]))
            y_equations.append(Symbol(item) - d.y - Symbol(rest[-1]))
        elif 'between' in line:
            variables.add(rest[2])
            variables.add(rest[-1])
            x_equations.append(2 * Symbol(item) - Symbol(rest[-1]) - Symbol(rest[2]))
            y_equations.append(2 * Symbol(item) - Symbol(rest[-1]) - Symbol(rest[2]))

        variables.add(item)

    all_symbols = [Symbol(v) for v in variables]
    solve_idx = all_symbols.index(Symbol(SOLVE_FOR))

    x_solution, = linsolve(x_equations, all_symbols)
    y_solution, = linsolve(y_equations, all_symbols)

    return f'{x_solution[solve_idx]},{y_solution[solve_idx]}'

print('part1:', part1(inp))
print('part2:', part2(inp))
