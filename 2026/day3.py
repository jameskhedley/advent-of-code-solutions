test0_1 = """
#...#
.....
.....
.....
#...#
"""
test1_1 = """
.#..#
.....
.....
.#..#
.....
"""
test2_1 = """
#.###
.##.#
##.##
.#.#.
.##.#
"""

def find_next_corner(grid, start_pos):
    x,y = start_pos
    for yy in range(y, len(grid)):
        for xx in range(x, len(grid[0])):
            if grid[yy][xx] == '#':
                return (xx,yy)

def find_squares(grid):
    squares = set()
    next_pos = find_next_corner(grid, (0,0))
    #walk right, down, diagonally down and right until the edges
    next_right = (next_pos[0] + 1, next_pos[1])
    next_down = (next_pos[0], next_pos[1] + 1)
    next_diag = (next_pos[0] + 1, next_pos[1] + 1)
    while True:
        #bounds check
        if next_right[0] >= len(grid[0]) or next_down[1] >= len(grid):
            break
        #found check
        if (grid[next_right[1]][next_right[0]] == '#' 
            and grid[next_down[1]][next_down[0]] == '#'
            and grid[next_diag[1]][next_diag[0]] == '#'):
            nsq = (tuple(next_pos), tuple(next_right), tuple(next_down), tuple(next_diag))
            squares.add(nsq)
            break

        next_right = (next_right[0] + 1, next_right[1])
        next_down = (next_down[0], next_down[1] + 1)
        next_diag = (next_diag[0] + 1, next_diag[1] + 1)
    return squares

def load_grid(grid_string):
    grid = []
    for line in grid_string.strip().split('\n'):
        grid.append(line)
    return grid

g0 = load_grid(test0_1)
g1 = load_grid(test1_1)
g2 = load_grid(test2_1)
if 1:
    assert(find_next_corner(g0, (0,0)) == (0,0))
    assert(find_next_corner(g1, (0,0)) == (1,0))
    assert(find_next_corner(g0, (0,2)) == (0,4))
    assert(find_next_corner(g0, (1,0)) == (4,0))
    assert(find_next_corner(g0, (2,4)) == (4,4))
    assert(len(find_squares(g0)) == 1)
    assert(len(find_squares(g1)) == 1)
    ans = find_squares(g2)
    print(ans)
    assert(len(find_squares(g2)) == 1)
    print("tests passed!")
ans = find_squares(g0)
print(ans)