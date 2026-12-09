from copy import deepcopy
print_times = {'|':2, '-':3, 'F':5, '7':7, 'L':11, 'J':13}
obstruct, dmg = "#","."
dirs = ('up', 'down', 'left', 'right')
connects = {'|': ('up', 'down'), '-': ('left','right'),
            'F': ('down', 'right'), '7':('left', 'down'),
            'L': ('up','right'), 'J': ('up','left')}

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

def fix_grid(g):
    def get_left(x,y):
        if x == 0: return '#'
        return grid[y][x-1]
    def get_right(x,y):
        if x == len(grid[0])-1: return '#'
        return grid[y][x+1]
    def get_down(x,y):
        if y == len(grid)-1: return '#'
        return grid[y+1][x]
    def get_up(x,y):
        if y == 0: return '#'
        return grid[y-1][x]
    
    grid = deepcopy(g)
    max_row = len(grid[0])-1
    max_col = len(grid)-1
    loops = 0
    diff = 1
    while diff > 0:
        loops+=1
        print(loops)
        print_grid(grid)
        old_grid = deepcopy(grid)
        for y,row in enumerate(grid):
            for x, cell in enumerate(row):
                if cell != '.': continue
                if (x,y) == (5,0) and loops>1:
                    print(x,y)
                up, down, left, right = (get_up(x,y), get_down(x,y), get_left(x,y), get_right(x,y))
                #hbar
                if left in ('F','L','-') and right in ('7','J','-'):
                    grid[y][x] = '-'
                #vbar
                if up in ('F','7','|') and down in ('L','J','|'):
                    grid[y][x] = '|'
                #F - down and right
                if up == '#' and right == '.' and left == '#' and down =='.':
                    grid[y][x] = 'F'
                #7 - down and left
                if up == '#' and right == '#' and left == '.' and down =='.':
                    grid[y][x] = '7'
                #L - up and right
                if up == '.' and right == '.' and left == '#' and down =='#':
                    grid[y][x] = 'L'
                #J - up and left
                if up == '.' and right == '#' and left == '.' and down =='#':
                    grid[y][x] = 'J'
        diff = calc_cost(grid) - calc_cost(old_grid)
    return grid



grid1 = parse_grid(broken_small)
fixed1 = fix_grid(grid1)
print_grid(fixed1)

test=False
test=True
if test:
    grid0 = parse_grid(tiny)
    assert(calc_cost(grid0)==50104)
    print("tests passed")

