from copy import deepcopy
print_times = {'|':2, '-':3, 'F':5, '7':7, 'L':11, 'J':13}
#obstruct, dmg = "#","."
#dirs = ('up', 'down', 'left', 'right')
#connects = {'|': ('up', 'down'), '-': ('left','right'),
#            'F': ('down', 'right'), '7':('left', 'down'),
#            'L': ('up','right'), 'J': ('up','left')}
connects_from_right = ('7','J','-')
connects_from_left = ('F','L','-')
connects_from_above = ('F','7','|')
connects_from_below = ('L','J','|')
blocks_left = ('7','J','#')
blocks_right = ('F','L','#')
blocks_down = ('F','7','#')
blocks_up = ('L','J','#')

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
    loops = 0
    diff = 1
    while diff > 0:
        loops+=1
        #print(loops)
        #print_grid(grid)
        old_grid = deepcopy(grid)
        for y,row in enumerate(grid):
            for x, cell in enumerate(row):
                if cell != '.': continue
                #if (x,y) == (0,1) and loops>1:
                #if (x,y) == (5,1) and loops>1:
                #    print(x,y)
                up, down, left, right = (get_up(x,y), get_down(x,y), get_left(x,y), get_right(x,y))

                #corners
                if left in blocks_left and up in blocks_up and not right in blocks_right and not down in blocks_down:
                    grid[y][x] = 'F'
                    continue
                if right in blocks_right and up in blocks_up and not left in blocks_left and not down in blocks_down:
                    grid[y][x] = '7'
                    continue
                if left in blocks_left and down in blocks_down and not right in blocks_right and not up in blocks_up:
                    grid[y][x] = 'L'
                    continue
                if right in blocks_right and down in blocks_down and not left in blocks_left and not up in blocks_up:
                    grid[y][x] = 'J'
                    continue
                if y==0 and x == 1:
                    print('break')

                possibles = []
                if left in connects_from_left and down not in blocks_down:
                    possibles.append('7')
                if right in connects_from_right and down not in blocks_down:
                    possibles.append('F')
                if right in connects_from_right and up not in blocks_up:
                    possibles.append('L')
                if left in connects_from_left and up not in blocks_up:
                    possibles.append('J')
                if left not in blocks_left and right not in blocks_right and (right in connects_from_right
                                                                              and left in connects_from_left):
                    #possibles.append('-')
                    pass
                if up not in blocks_up and down not in blocks_down and (up in connects_from_above
                                                                              and down in connects_from_below):
                    #possibles.append('|')
                    pass
                # if len(possibles) == 1:
                #     grid[y][x] = possibles[0]
                #hbar
                if left in ('F','L','-') and right in ('7','J','-'):
                    grid[y][x] = '-'
                #vbar
                if up in ('F','7','|') and down in ('L','J','|'):
                    grid[y][x] = '|'


        diff = calc_cost(grid) - calc_cost(old_grid)
    return grid

grid1 = parse_grid(broken_small)
fixed1 = fix_grid(grid1)
print_grid(fixed1)

# grid2 = parse_grid(broken_test)
# fixed2 = fix_grid(grid2)
# print_grid(fixed2)

test=False
#test=True
if test:
    grid0 = parse_grid(tiny)
    assert(calc_cost(grid0)==50104)
    print("tests passed")
    grid3 = parse_grid(fixed_test)
    assert(calc_cost(grid3)==1853455)
    grid2 = parse_grid(broken_test)
    fixed2 = fix_grid(grid2)
    assert(calc_cost(fixed2)==1853455)
    print("tests passed")

