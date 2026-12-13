from collections import deque

UP = (0,-1)
DOWN = (0,1)
LEFT = (-1,0)
RIGHT = (1,0)

def print_grid(grid):
    for row in grid:
        print(''.join(row))
    print(' '*len(grid[0]))

def parse_grid_from_file(file):
    maps = []
    with open(file) as h0:
        lines = h0.readlines()
    rows = []
    map = []
    for line in lines:
        if line == '\n':
            maps.append(list(map))
            map = []
        else:
            map.append(list(line.strip()))
    return maps

def get_nbors(grid, x, y, any=False):
    nbors = []
    for dir in (UP, DOWN, LEFT, RIGHT):
        nx, ny = x+dir[0], y+dir[1]
        if grid[ny][nx] != "#":
            nbors.append((nx,ny))
    if not any:
        if len(nbors) == 1 and grid[nbors[0][1]][nbors[0][0]] != '.':
            nbors = [] # dead end
    return nbors

def search(grid, start_pos):
    qq = deque([])
    qq.append(start_pos)
    #scores = {start_pos: 0}
    grid[start_pos[1]][start_pos[0]] = '0'
    while qq:
        x, y = qq.popleft() #bfs pops from left
        #score = scores[(x,y)]
        score = int(grid[y][x])
        nbors = get_nbors(grid, x, y)
        for nx, ny in nbors:
            nscore = score + 1
            if grid[ny][nx] == '.':
                grid[ny][nx] = str(nscore)
                qq.append((nx,ny))
            elif grid[ny][nx] == 'S':
                continue
            else:
                old_score = int(grid[y][x])
                if nscore < old_score:
                    grid[ny][nx] = str(nscore)
                    qq.append((nx,ny))
            
    return grid

def search_grid_for_char(grid, char):
    found = []
    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            if cell == char:
                found.append((x,y))
    return found

def calc(grid):
    poses={}
    robots = search_grid_for_char(grid, '@')
    for robot in robots:
        grid = search(grid, robot)
    shelters = search_grid_for_char(grid, 'S')
    ans = 0
    for (x,y) in shelters:
        nbors = get_nbors(grid, x, y, any=True)
        min_score = 999999999999
        for nbor in nbors:
            nx, ny = nbor[0],nbor[1]
            if grid[ny][nx] == '.':
                continue
            nscore = int(grid[ny][nx])
            if nscore < min_score:
                min_score = nscore
                poses[(x,y)] = nscore + 1
            min_score = min(min_score, nscore)
        ans = ans + min_score + 1
    print_grid(grid)
    return(ans, poses, grid)

maps = parse_grid_from_file('day10_ex.txt')
#maps = parse_grid_from_file('day10_data.txt')
def part1():
    ans = 1
    for map in maps:
        mscore, _, _ = calc(map)
        ans *= mscore
    print(ans)

#part1()
_, poses, grid = calc(maps[0])
print(poses)

