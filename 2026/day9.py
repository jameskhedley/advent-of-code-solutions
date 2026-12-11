from copy import deepcopy
from collections import deque

print_times = {'|':2, '-':3, 'F':5, '7':7, 'L':11, 'J':13}
UP, DOWN, LEFT, RIGHT = 1, 2, 4, 8
DIRS = [
    (-1, 0, UP, DOWN),  # (dr, dc, my_dir, opposite_dir)
    (1, 0, DOWN, UP),
    (0, -1, LEFT, RIGHT),
    (0, 1, RIGHT, LEFT),
]
PIECES = {
    "|": UP | DOWN,
    "-": LEFT | RIGHT,
    "L": UP | RIGHT,
    "F": DOWN | RIGHT,
    "J": UP | LEFT,
    "7": DOWN | LEFT,
}
UP2 = (0,-1)
DOWN2 = (0,1)
LEFT2 = (-1,0)
RIGHT2 = (1,0)
PIECES2 = {
    "|": (UP2, DOWN2),
    "-": (LEFT2, RIGHT2),
    "L": (UP2, RIGHT2),
    "F": (DOWN2, RIGHT2),
    "J": (UP2, LEFT2),
    "7": (DOWN2, LEFT2),
}

tiny = """
F-7
|#|
L-J
"""

broken_small = """
...#..
......
F...F.
L..7..
......
...#..
"""

fixed_small = """
F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ
"""

broken_test = """
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""

fixed_test = """
F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J
"""

def parse_grid(lines):
    rows = []
    for line in lines.split('\n'):
        if not line: continue
        rows.append(list(line.strip()))
    return rows

def parse_grid_from_file(lines):
    rows = []
    for line in lines:
        rows.append(list(line.strip()))
    return rows

def print_grid(grid):
    for row in grid:
        print(''.join(row))
    print('='*len(grid[0]))

def calc_cost(grid):
    cost = 0
    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            if not cell in print_times:
                continue
            base_cost = print_times[cell]
            pos_fac = 1 + (x*1000) + y
            cost += base_cost * pos_fac
    return cost

def cell_possibles(grid, cell, y, x):
    if cell != '.': return []
    req = 0
    forb = 0
    for dr, dc, my_dir, opp_dir in DIRS:
        nr, nc = y + dr, x + dc
        if not (0 <= nr < len(grid) and 0 <= nc < len(grid[0])) or grid[nr][nc] == "#":
            forb |= my_dir
        elif grid[nr][nc] in PIECES:
            if PIECES[grid[nr][nc]] & opp_dir:
                req |= my_dir
            else:
                forb |= my_dir
    matches = [
        check for check, mask in PIECES.items() 
        if (mask & req) == req and (mask & forb) == 0]
    return matches

def fix_grid(g):
    grid = deepcopy(g)
    loops = 0
    diff = 1
    while diff > 0:
        loops+=1
        old_grid = deepcopy(grid)
        for y,row in enumerate(grid):
            for x, cell in enumerate(row):
                matches = cell_possibles(grid, cell, y, x)
                if len(matches) == 1:
                    grid[y][x] = matches[0]
        diff = calc_cost(grid) - calc_cost(old_grid)
    return grid

def count_obstructions(grid):
    obs = []
    for y,row in enumerate(grid):
        for x, cell in enumerate(row):
                if cell == '#': 
                    obs.append((x,y))
    return len(obs)

def would_close_loop(grid, piece, pos): #any closed loop smaller than grid size - obstructions is bad
    full_len = len(grid)*len(grid[0]) - count_obstructions(grid)
    x,y = pos
    grid[y][x] = piece
    dirs = PIECES2[grid[y][x]]
    exits = []
    for dir in dirs:
        nx, ny = x + dir[0], y + dir[1]
        if (nx < len(grid[0]) and nx >= 0) and (ny < len(grid) and ny >= 0) and grid[ny][nx] != ".":
            exits.append((nx,ny))

    visited = set([pos])
    qq = deque([pos])
    while qq:
        cx, cy = qq.pop()
        if grid[cy][cx] == '.':
            return False # open end
        for dir in PIECES2[grid[cy][cx]]:
            nx, ny = cx + dir[0], cy + dir[1]
            if (nx < len(grid[0]) and nx >= 0) and (ny < len(grid) and ny >= 0) and grid[ny][nx] != "#":
                if (nx, ny) not in visited:
                    visited.add((nx, ny))
                    qq.append((nx, ny))
    return len(visited) < full_len

def validate_loop(grid): #slowest part, could be sped up
    plen = 0
    full_len = len(grid)*len(grid[0]) - count_obstructions(grid)
    seen = set()
    for y,row in enumerate(grid):
        for x, cell in enumerate(row):
            qq = deque([(0,0),])
            while qq:
                x,y = qq.pop()
                seen.add((x,y))
                cell = grid[y][x]
                if cell == '.': continue
                dirs = PIECES2[cell]
                for dir in dirs:
                    nx, ny = x + dir[0], y + dir[1]
                    if (nx < len(grid[0]) and nx >= 0) and (ny < len(grid) and ny >= 0) and grid[ny][nx] != "#":
                        if (nx,ny) in seen:
                            continue
                        plen += 1
                        qq.append((nx,ny))
    return plen == full_len

def empty_cells(grid):
    zeros, ones, twos = [],[],[]
    for y,row in enumerate(grid):
        for x, cell in enumerate(row):
                if cell == '.': 
                    matches = cell_possibles(grid, cell, y, x)
                    if len(matches) == 0:
                        zeros.append((x,y))
                        return zeros, [], []
                    elif len(matches) == 1:
                        ones.append((x,y))
                    elif len(matches) == 2:
                        twos.append((x,y))
    return zeros, ones, twos

def complete_grid(g):
    grid = deepcopy(g)
    zeros, ones, twos = empty_cells(grid)
    if zeros:
        return False
    while ones:
        x,y = ones.pop()
        
        cell = grid[y][x]
        matches = cell_possibles(grid, cell, y, x)
        if matches:
            match = matches[0]
            if not would_close_loop(grid, match, (x,y)):
                grid[y][x] = match
                zeros, ones, twos = empty_cells(grid)
            else:
                return None
    zeros, ones, twos = empty_cells(grid)
    if zeros:
        return False
    while twos:
        x,y = twos.pop(0)
        cell = grid[y][x]
        matches = cell_possibles(grid, cell, y, x)
        for match in matches:
            try_grid = deepcopy(grid)
            try_grid[y][x] = match
            try_grid = complete_grid(try_grid)
            #zeros, ones, twos = empty_cells(try_grid)
            if try_grid:
                z,o,t = empty_cells(try_grid)
                if not o and not t and not z:
                    if validate_loop(try_grid):
                        return try_grid #assuming only one completed grid possible
        return None #neither completes
    return grid

completed0 = """
F-7#F7
L7|FJ|
FJLJFJ
L7F7L7
FJ|L7|
L-J#LJ
"""

loop_detect_test = """
F-7#F7
L.J...
F..JF.
L..7..
F.....
L-J#LJ
"""


test=False
test=True
if test:
    grid0 = parse_grid(tiny)
    assert(calc_cost(grid0)==50104)
    grid3 = parse_grid(fixed_test)
    assert(calc_cost(grid3)==1853455)
    grid2 = parse_grid(broken_test)
    fixed2 = fix_grid(grid2)
    assert(calc_cost(fixed2)==1853455)
    grid4 = parse_grid(completed0)
    assert(validate_loop(grid4)==True)
    grid1 = parse_grid(broken_small)
    fixed1 = fix_grid(grid1)
    complete1 = complete_grid(fixed1)

    grid5 = parse_grid(loop_detect_test)
    assert(would_close_loop(grid5, "-", (1,1))==True)
    assert(would_close_loop(grid5, "7", (1,1))==False)

    grid4 = parse_grid(broken_test)
    fixed2 = fix_grid(grid4)
    complete2 = complete_grid(fixed2)
    assert(calc_cost(complete2)==2663193)

    print("tests passed")

def part1():
    with open('day9_data.txt') as h0:
        lines = h0.readlines()
    grid = parse_grid_from_file(lines)
    fixed = fix_grid(grid)
    cost = calc_cost(fixed)
    print("part 1: %d" % cost)

def part2():
    with open('day9_data.txt') as h0:
        lines = h0.readlines()
    grid = parse_grid_from_file(lines)
    fixed = fix_grid(grid)
    completed = complete_grid(fixed)
    cost = calc_cost(completed)
    print("part 2: %d" % cost)

part1()
part2()