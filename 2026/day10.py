from collections import deque
import heapq
from copy import deepcopy

UP = (0,-1)
DOWN = (0,1)
LEFT = (-1,0)
RIGHT = (1,0)

def print_grid(grid):
    for row in grid:
        frow = []
        for cell in row:
            if cell == '#': frow.append('# ')
            elif cell == '.': frow.append('. ')
            elif cell == 'S': frow.append('S ')
            elif cell == '@': frow.append('@ ')
            elif cell == 'E': frow.append('E ')
            else:
                frow.append('%02d' % int(cell))
        print(''.join(frow))
    #print(' '*len(grid[0]))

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

def search(grid, start_pos, end_char, stop_at_end=True):
    qq = deque([])
    qq.append(start_pos)
    grid[start_pos[1]][start_pos[0]] = '0'
    while qq:
        x, y = qq.popleft() #bfs pops from left
        if (x,y) == (4,5):
            print('break')
        score = int(grid[y][x])
        nbors = get_nbors(grid, x, y)
        for nx, ny in nbors:
            nscore = score + 1
            if grid[ny][nx] == '.':
                grid[ny][nx] = str(nscore)
                qq.append((nx,ny))
            elif grid[ny][nx] == '@' and (nx,ny) != start_pos:
                grid[ny][nx] = str(nscore)
                qq.append((nx,ny))
            elif grid[ny][nx] == end_char:
                grid[ny][nx] = str(nscore)
                if stop_at_end:
                    continue
                qq.append((nx,ny))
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

def calc(g, start_char, end_char, stop_at_end=True):
    grid = deepcopy(g)
    poses={}
    robots = search_grid_for_char(grid, start_char)
    shelters = search_grid_for_char(grid, end_char)
    for robot in robots:
        grid = search(grid, robot, 'S', stop_at_end)
    ans = 0
    for (x,y) in shelters:
        nbors = get_nbors(grid, x, y, any=True)
        min_score = 999999999999
        for nbor in nbors:
            nx, ny = nbor[0],nbor[1]
            if grid[ny][nx] == '.':
                continue
            #if grid[ny][nx] == '@': 
            #    continue
            nscore = int(grid[ny][nx])
            if nscore < min_score:
                min_score = nscore
                poses[(x,y)] = nscore + 1
            min_score = min(min_score, nscore)
        ans = ans + min_score + 1
    #print_grid(grid)
    return(ans, poses, grid)

def search_dead_ends(g, end_char):
    grid = deepcopy(g)
    dead = []
    robots = search_grid_for_char(grid, '@')
    seen = set()
    for robot in robots:
        qq = deque([])
        qq.append(robot)
        while qq:
            x, y = qq.popleft() #bfs pops from left
            if (x, y) == (9,3):
                print('break')

            seen.add((x,y))
            nbors = get_nbors(grid, x, y, False)
            if len(nbors) == 1 and nbors[0] in seen and grid[y][x] == '.':
                dead.append((x,y))
                grid[y][x] = 'E'
                continue
            for nx, ny in nbors:
                if grid[ny][nx] == end_char:
                    continue
                else:
                    if (nx,ny) not in seen:
                        qq.append((nx,ny))

    # fill in Es later
    return dead, grid

def calc_all(g, start_char):
    grid = deepcopy(g)
    robots = search_grid_for_char(grid, start_char)
    for robot in robots:
        grid = search(grid, robot, '?')

    return grid

def move_triple_pos(cposes, d):
    nposes = []
    for cpos in cposes:
        npos = cpos[0] + d[0], cpos[1] + d[1]
        nposes.append(npos)
    return nposes

def calc_fgh(fw_grid, rev_grid, node):
    f = g = h = 0
    # g= cost of current cell (fwd_grid), h = cost to destination (rev_grid), f=g+h
    for pos in node['pos']:
        g += int(fw_grid[pos[1]][pos[0]])
        h += int(rev_grid[pos[1]][pos[0]])
        #h = max(h, int(rev_grid[pos[1]][pos[0]]))
    f = g+h
    return f,g,h

def get_path(current_node):
    path = []
    current = current_node
    while current is not None:
        path.append(current['last_dir'])
        current = current['parent']
    return ''.join(path[::-1][1:]) # Return reversed path

from line_profiler import profile
@profile
def astar(fw_grid, rev_grid, sposes, eposes):
    def new_node(parent, pos):
        node = {'parent': parent, 'pos': pos, 'f': 0, 'g': 0, 'h':0, 'last_dir': None}
        return node
    
    start_node = new_node(None, sposes)
    start_node['g'] = start_node['h'] = start_node['f'] = 0
    end_node = new_node(None, eposes)
    end_node['g'] = end_node['h'] = end_node['f'] = 0

    # Initialize both open and closed list
    open_list = []
    closed_list = set()
    open_list.append(start_node)
    #heapq.heappush(open_list, start_node)
    while len(open_list) > 0:
        current_node = open_list[0]
        current_index = 0
        for index, item in enumerate(open_list):
            if item['f'] < current_node['f']:
                current_node = item
                current_index = index
        # Pop current off open list, add to closed list
        open_list.pop(current_index)
        closed_list.add(tuple(current_node['pos']))

        #print(current_node['pos'])
        print(get_path(current_node))
        # Found the goal
        if current_node['pos'] == end_node['pos']:
            found = get_path(current_node)
            return found
        children = []
        for new_position, code in [((0, -1),'U'), ((0, 1),'D'), ((-1, 0), 'L'), ((1, 0),'R')]: # Adjacent squares
            # Get node position
            node_position = move_triple_pos(current_node['pos'], new_position)
            # Make sure walkable terrain
            ok = True
            after_pos = list(node_position)
            for idx, tpos in enumerate(node_position):
                if tpos[0] > len(fw_grid[0]) or tpos[1] > len(fw_grid):
                    ok = False
                    break
                if fw_grid[tpos[1]][tpos[0]] == '#': # keep the same position
                    after_pos[idx] = current_node['pos'][idx]
                else:
                    after_pos[idx] = tpos
            if not ok:
                continue
            # Create new node
            nnode = new_node(current_node, after_pos)
            nnode['last_dir'] = code
            # Append
            children.append(nnode)

        # Loop through children
        for child in children:
            if tuple(child['pos']) in closed_list: continue

            # Create the f, g, and h values - calc combined for all three moves
            child['f'], child['g'], child['h'] = calc_fgh(fw_grid, rev_grid, child)

            # Child is already in the open list
            for open_node in open_list:
                if child['pos'] == open_node['pos'] and child['g'] > open_node['g']:
                    continue

            # Add the child to the open list
            open_list.append(child)
    return []

maps = parse_grid_from_file('day10_ex.txt')
#maps = parse_grid_from_file('day10_data.txt')
def part1():
    ans = 1
    for amap in maps:
        mscore, _, _ = calc(amap, '@', 'S')
        ans *= mscore
    print(ans)

def part2():
    #for amap in maps[0:1]:
    for amap in maps[1:2]:
    #for amap in maps:
        _, _, fw_grid = calc(amap, '@', 'S', stop_at_end=False)
        _, _ , rev_grid = calc(amap, 'S', '@')
        sposes = search_grid_for_char(amap, '@')
        eposes = search_grid_for_char(amap, 'S')
        path = astar(fw_grid, rev_grid, sposes, eposes)
        #print(''.join(path[1:]))
        print(path)
        print(len(path))

#part1()
part2()

