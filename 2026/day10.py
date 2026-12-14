from collections import deque
import heapq
from copy import deepcopy

INF = 9999999999999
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

def print_grid_big(grid):
    for row in grid:
        frow = []
        for cell in row:
            if cell == '#': frow.append('#  ')
            elif cell == '.': frow.append('.  ')
            elif cell == 'S': frow.append('S  ')
            elif cell == '@': frow.append('@  ')
            elif cell == 'E': frow.append('E  ')
            else:
                frow.append('%03d' % int(cell))
        print(''.join(frow))

def parse_grid_from_file(file):
    maps = []
    with open(file) as h0:
        lines = h0.readlines()

    map = []
    for idx, line in enumerate(lines):
        #if line == '\n' or idx == len(lines)-1:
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
            nscore = int(grid[ny][nx])
            if nscore < min_score:
                min_score = nscore
                poses[(x,y)] = nscore + 1
            min_score = min(min_score, nscore)
        ans = ans + min_score + 1
    return(ans, poses, grid)

def move_triple_pos(cposes, d):
    nposes = []
    for cpos in cposes:
        npos = cpos[0] + d[0], cpos[1] + d[1]
        nposes.append(npos)
    return nposes

def calc_fgh(rev_grid, node):
    f = g = h = 0
    # g= cost of current cell (fwd_grid), h = cost to destination (rev_grid), f=g+h
    for pos in node.pos:
        #g += int(fw_grid[pos[1]][pos[0]])
        g = len(get_path(node))
        #h += int(rev_grid[pos[1]][pos[0]])
        h = max(h, int(rev_grid[pos[1]][pos[0]]))
    f = g+h
    return f,g,h

def get_path(current_node):
    path = []
    current = current_node
    while current is not None:
        path.append(current.last_dir)
        current = current.parent
    return ''.join(path[::-1][1:]) # Return reversed path

class Cell:
    def __init__(self, parent, pos):
        self.parent = parent
        self.pos = pos
        self.f = 0
        self.g = 0
        self.h = 0
        self.last_dir = None
    def __eq__(self, other):
        return self.pos== other.pos
    def __lt__(self, other):
      return self.f < other.f
    def __gt__(self, other):
      return self.f > other.f

#from line_profiler import profile
#@profile
def astar(rev_grid, sposes, eposes):
    # def new_node(parent, pos): # better to use classes here so can override operators
    #     node = {'parent': parent, 'pos': pos, 'f': 0, 'g': 0, 'h':0, 'last_dir': None}
    #     return node
    
    start_node = Cell(None, sposes)
    start_node.g = start_node.h = start_node.f = 0
    end_node = Cell(None, eposes)
    end_node.g = end_node.h = end_node.f = 0
    #use to prune bad g nodes
    best_g = {tuple(start_node.pos): 0}
    # Initialize both open and closed list
    open_list = []
    heapq.heapify(open_list) 
    closed_list = set()
    heapq.heappush(open_list, start_node)
    while len(open_list) > 0:
        #pop from q
        current_node = heapq.heappop(open_list)
        closed_list.add(tuple(current_node.pos))

        # prune high g
        if current_node.g > best_g.get(tuple(current_node.pos), INF):
            continue

        # Found the goal
        if current_node.pos == end_node.pos:
            found = get_path(current_node)
            return found
        children = []
        for new_position, code in [((0, -1),'U'), ((0, 1),'D'), ((-1, 0), 'L'), ((1, 0),'R')]: # Adjacent squares
            # Get node position
            node_position = move_triple_pos(current_node.pos, new_position)
            # Make sure walkable terrain
            ok = True
            after_pos = list(node_position)
            for idx, tpos in enumerate(node_position):
                if tpos[0] > len(rev_grid[0]) or tpos[1] > len(rev_grid):
                    ok = False
                    break
                if rev_grid[tpos[1]][tpos[0]] == '#': # keep the same position
                    after_pos[idx] = current_node.pos[idx]
                else:
                    after_pos[idx] = tpos
            if not ok:
                continue
            # Create new node
            nnode = Cell(current_node, after_pos)
            nnode.last_dir = code
            # Append
            children.append(nnode)

        # Loop through children
        for child in children:
            if tuple(child.pos) in closed_list: continue

            # Create the f, g, and h values - calc combined for all three moves
            child.f, child.g, child.h = calc_fgh(rev_grid, child)

            # Add the child to the open list
            if child.g < best_g.get(tuple(child.pos), INF):
                best_g[tuple(child.pos)] = child.g
                heapq.heappush(open_list, child)
    return []

#maps = parse_grid_from_file('day10_ex.txt')
maps = parse_grid_from_file('day10_data.txt')
def part1():
    ans = 1
    for amap in maps:
        mscore, _, _ = calc(amap, '@', 'S')
        ans *= mscore
    print("Part 1: %d" % ans)

def part2():
    ans = 1
    #for amap in maps[4:]:
    #for amap in maps[1:2]:
    for amap in maps:
        _, _ , rev_grid = calc(amap, 'S', '@')
        #print_grid_big(rev_grid)
        #continue
        sposes = search_grid_for_char(amap, '@')
        eposes = search_grid_for_char(amap, 'S')
        path = astar(rev_grid, sposes, eposes)
        #print(''.join(path[1:]))
        #print(path)
        print(len(path))
        ans *= len(path)
    print("Part 2: %d" % ans)

#part1()
part2()

