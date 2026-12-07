import sys
from dataclasses import dataclass
from functools import cache
from sympy import Symbol, linsolve


@dataclass
class Point:
    x: int
    y: int

    @classmethod
    def from_str(cls, s):
        return cls(*map(int, s.split(',')))

    def __str__(self):
        return f'{self.x},{self.y}'

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def between(self, other):
        return Point(
            (self.x + other.x) // 2,
            (self.y + other.y) // 2,
        )


def parse_input():
    locations = []

    for line in sys.stdin:
        item, *rest = line.split()

        if 'at' in rest:
            loc = ('AT', Point.from_str(rest[-1]))
        elif 'from' in rest:
            loc = ('FROM', rest[-1], Point.from_str(rest[1]))
        elif 'between' in rest:
            loc = ('BW', rest[2], rest[-1])
        else:
            raise ValueError(f'Unparsable: {line}')

        locations.append((item, loc))

    return locations


def part1(inp):
    locations = dict(inp)

    @cache
    def get_location(item):
        match locations[item]:
            case 'AT', point:
                return point
            case 'FROM', other, offset:
                return get_location(other) + offset
            case 'BW', a, b:
                return get_location(a).between(get_location(b))

    return get_location('SHOVEL')


def part2(inp):
    x_equations, y_equations = [], []

    for item, loc in inp:
        s = Symbol(item)

        match loc:
            case 'AT', point:
                expr = s
            case 'FROM', other, point:
                expr = s - Symbol(other)
            case 'BW', a, b:
                expr = 2 * s - Symbol(a) - Symbol(b)
                point = Point(0, 0)

        x_equations.append(expr - point.x)
        y_equations.append(expr - point.y)

    variables = sorted(
        set().union(*(eq.free_symbols for eq in x_equations)),
        key=str,
    )
    idx = variables.index(Symbol('X'))

    x_solution, = linsolve(x_equations, variables)
    y_solution, = linsolve(y_equations, variables)

    return Point(x_solution[idx], y_solution[idx])


inp = parse_input()
print('part1:', part1(inp))
print('part2:', part2(inp))
