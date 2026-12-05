
def fill(data, start):
    queue = deque([start])
    filled = set()
    counted = set()
    visited = set()
    while queue:
        lf = len(filled)
        if lf % 100000 == 0 and lf not in counted:
            counted.add(lf)
            print("fill found: %d" % (lf))
        pos = queue.popleft() #bfs pops from left
        filled.add(pos)
        for npos in adjacent_to(pos):
            if npos in visited or npos in data:
                continue
            visited.add(npos)
            if npos not in data:
                queue.append(npos)
    return filled

def j0(all_cells_red_or_green, red_green, dist):
    # sort longesr first
    dist_desc = dict(sorted([(dx,dy) for dx,dy in dist.items()], key=lambda x: x[1], reverse=True))
    count = 0
    for (x0,y0),(x1,y1) in dist.keys():
        count+=1
        print("%d/%d" % (count, len(dist)))
        if all_cells_red_or_green(x0, x1, y0, y1, red_green):
            mx = max(x0,x1) - min(x0,x1)
            my = max(y0,y1) - min(y0,y1)
            ans = (mx+1)*(my+1)
            break

def adjacent_to(pos):
    top_middle = (-1, 0)
    left = (0, -1)
    right = (0, 1)
    bottom_middle = (1, 0)
    four = (
             (pos[0] + top_middle[0], pos[1] + top_middle[1]),
             (pos[0] + left[0], pos[1] + left[1]),
             (pos[0] + right[0], pos[1] + right[1]),
             (pos[0] + bottom_middle[0], pos[1] + bottom_middle[1]),
             )
    return four

def all_cells_red_or_green(x0,x1,y0,y1, red_green):
    xmax = max(x0,x1)
    xmin = min(x0,x1)
    ymax = max(y0,y1)
    ymin = min(y0,y1)
    all_inside = True
    for xx in range(xmin, xmax+1):
        yvals = list(range(ymin, ymax+1))
        if not all([(xx, yy) in red_green for yy in yvals]):
            all_inside = False
            break
        
    return all_inside

def blah():
    #make one list of vertical lines and one list of horizontal lines
    h_lines = [(k,v['horiz']) for k,v  in borderlines.items()]
    v_lines = [(k,v['vert']) for k,v  in borderlines.items()]
    dist_desc = dict(sorted([(dx,dy) for dx,dy in dist.items()], key=lambda x: x[1], reverse=True))
    for (x0,y0),(x1,y1) in dist_desc.keys():
        # ((9, 5), (2, 3)) => vert0: (2,3),(2,5), vert1: (9,3),(9,5), horiz0: (2,3),(9,3), horiz1: (2,5),(9,5)
        intersect = False
        vert0 = (x1, y1),(x1,y0)
        vert1 = (x0, y1),(x0,y0)
        horiz0 = (x1,y1),(x0,y1)
        horiz1 = (x1,y0),(x0,y0)
        for vl in v_lines:
            # think this is right!
            border_points= set([(vl[0][0],x) for x in range(vl[0][1],vl[1][1]+1)])
            candi_points = set([(x,horiz0[0][1]) for x in range(horiz0[0][0],horiz0[1][0]+1)])
            int0 = border_points.intersection(candi_points)
            if len(int0) % 2 == 1:
                intersect = True
                break
            border_points= set([(vl[0][0],x) for x in range(vl[0][1],vl[1][1]+1)])
            candi_points = set([(x,horiz1[0][1]) for x in range(horiz1[0][0],horiz1[1][0]+1)])
            int1 = border_points.intersection(candi_points)
            if len(int1) % 2 == 1:
                intersect = True
                break
        if intersect:
            continue
        for hl in h_lines:
            # think this is right!
            border_points= set([(hl[0][0],x) for x in range(hl[0][1],hl[1][1]+1)])
            candi_points = set([(x,vert0[0][1]) for x in range(vert0[0][0],vert0[1][0]+1)])
            int0 = border_points.intersection(candi_points)
            if len(int0) % 2 == 1:
                intersect = True
                break
            border_points= set([(hl[0][0],x) for x in range(hl[0][1],hl[1][1]+1)])
            candi_points = set([(x,vert1[0][1]) for x in range(vert1[0][0],vert1[1][0]+1)])
            int1 = border_points.intersection(candi_points)
            if len(int1) % 2 == 1:
                intersect = True
                break
        if not intersect:
            mx = max(x0,x1) - min(x0,x1)
            my = max(y0,y1) - min(y0,y1)
            ans = (mx+1)*(my+1)
            break