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
test3_2 = """
#..#
.##.
.##.
#..#
"""
test4_5 = """
#.#.#
.....
#.#.#
.....
#.#.#
"""
test5_30 = """
#####
#####
#####
#####
#####
"""
test6_1 = """
.#...
....#
.....
#....
...#.
"""
test7_1 = """
..#..
.....
#...#
.....
..#..
"""
test8_6 = """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""
def load_grid(grid_string):
    grid = []
    for line in grid_string.strip().split('\n'):
        grid.append(line)
    return grid

def find_next_corner(grid, start_pos, init=False, to_right=False, skip=[]):
    #if specify start pos which has a corner, should return the corner after
    #to find first corner of all, call with init==True
    x,y = start_pos
    #debug = []
    for yy in range(y, len(grid)):
        sx = x if yy == y else 0
        if to_right:
            sx = x+1
        for xx in range(sx, len(grid[0])):
            #debug.append((xx,yy))
            if grid[yy][xx] == '#':
                if ((xx,yy) != start_pos) or init:
                    if (xx,yy) not in skip:
                        return (xx,yy)
    return None

def get_trees(grid):
    trees = list()
    for y in range(0, len(grid)):
        for x in range(0, len(grid[0])):
            if grid[y][x] == '#':
                trees.append((x,y))
    return trees

def find_next_corner_from(trees, top_left, start_pos):
    spidx = trees.index(start_pos)
    for tree in trees[spidx+1:]:
        if tree[0] > top_left[0] and tree[1] > top_left[1]:
            return tree

def find_squares_pt1(grid):
    squares = set()
    next_pos = find_next_corner(grid, (0,0), True)
    while next_pos:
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

            next_right = (next_right[0] + 1, next_right[1])
            next_down = (next_down[0], next_down[1] + 1)
            next_diag = (next_diag[0] + 1, next_diag[1] + 1)
        next_pos = find_next_corner(grid, next_pos)
    return squares

def find_squares_pt2(grid):
    trees = get_trees(grid)
    squares = set()
    next_pos = find_next_corner(grid, (0,0), True)
    while next_pos:
        candidates = []
        #find all candidate points below and to the right of the current position
        candi = find_next_corner_from(trees, next_pos, next_pos)
        while candi:
            candidates.append(candi)
            candi = find_next_corner_from(trees, next_pos, candi)
        for candi in candidates:
            dx, dy = candi[0] - next_pos[0], candi[1] - next_pos[1]
            #candi will be the second corner clockwise, dx and dy will always be positive
            corner3 = (candi[0] - dy, candi[1] + dx) # maths? just trust me bro
            corner4 = (next_pos[0] - dy, next_pos[1] + dx)
            #bounds check
            valid = True
            for corn in [corner3, corner4]:
                if corn[0] < 0 or corn[0] > len(grid[0]) -1 or corn[1] < 0 or corn[1] > len(grid) -1:
                    valid = False
                    break
            if not valid:
                continue
            #corners have trees?
            for corn in [corner3, corner4]:
                if grid[corn[1]][corn[0]] != '#':
                    valid = False
                    break
            if valid:
                nsq = nsq = (tuple(next_pos), tuple(candi), tuple(corner3), tuple(corner4))
                squares.add(nsq)
                if len(squares) % 100 == 0:
                    print("Found %d rotated squares" % len(squares))
        next_pos = find_next_corner(grid, next_pos)
    return squares

if 1:
    g0 = load_grid(test0_1)
    g1 = load_grid(test1_1)
    g2 = load_grid(test2_1)
    g3 = load_grid(test3_2)
    g4 = load_grid(test4_5)
    g5 = load_grid(test5_30)
    g6 = load_grid(test6_1)
    g7 = load_grid(test7_1)
    g8 = load_grid(test8_6)
    assert(find_next_corner(g0, (0,0), True) == (0,0))
    assert(find_next_corner(g0, (4,4)) == None)
    assert(find_next_corner(g1, (0,0)) == (1,0))
    assert(find_next_corner(g0, (0,2)) == (0,4))
    assert(find_next_corner(g0, (1,0)) == (4,0))
    assert(find_next_corner(g0, (2,4)) == (4,4))
    assert(find_next_corner(g2, (4,0)) == (1,1))
    tpos = find_next_corner(g2,(0,0), True)
    lpos = []
    for i in range(5):
        tpos = find_next_corner(g2,tpos)
        lpos.append(tpos)
    assert(lpos==[(2,0),(3,0),(4,0),(1,1),(2,1)])
    
    assert(len(find_squares_pt1(g0)) == 1)
    assert(len(find_squares_pt1(g1)) == 1)
    assert(len(find_squares_pt1(g2)) == 1)
    assert(len(find_squares_pt1(g3)) == 2)
    assert(len(find_squares_pt1(g4)) == 5)
    assert(len(find_squares_pt1(g5)) == 30)
    #pt2
    g8trees = get_trees(g8)
    assert(len(find_squares_pt2(g6)) == 1)
    assert(len(find_squares_pt2(g7)) == 1)
    tpos = find_next_corner(g8,(0,0), True)
    npos = tuple(tpos)
    lpos = []
    while tpos:
        tpos = find_next_corner(g8, npos, False, True, lpos)
        lpos.append(tpos)
    tpos = find_next_corner(g8,(0,0), True)
    npos = tuple(tpos)
    mpos = []
    while tpos:
        tpos = find_next_corner_from(g8trees, npos, tpos)
        mpos.append(tpos)
    assert(lpos==mpos)
    assert(len(find_squares_pt2(g8)) == 6)
    print("tests passed!")

lines = ''.join(open("./day3_data.txt").readlines())
gg = load_grid(lines)
def pt1():
    ans = find_squares_pt1(gg)
    print("Part 1 answer: %d" % len(ans))

def pt2():
    ans1 = find_squares_pt1(gg)
    ans2 = find_squares_pt2(gg)
    ans = ans1.union(ans2)
    print("Part 2 answer: %d" % len(ans))

pt1()
pt2()