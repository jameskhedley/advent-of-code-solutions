from collections import deque
from PIL import Image, ImageDraw
from z3 import Int, Real, Solver, sat

def parse(fn):
    known = {}
    betweens = []
    froms = []
    all = set()
    with open(fn) as h0:
        lines = h0.readlines()
    for line in lines:
        if 'SHOVEL' in line:
            print('break')
        if "is at" in line:
            pos = line.index("is at")
            label = line[:pos-1]
            index = tuple([float(x) for x in line.strip()[pos+6:].split(',')])
            known[label] = index
            all.add(label)
        elif "from" in line:
            # B is +17,-161 from A
            pfrom = line.index("from")
            pis = line.index("is")
            dest = line[:pis-1]
            start = line.strip()[pfrom+5:]
            offset = tuple([float(x) for x in line.strip()[pis+3:pfrom-1].split(',')])
            froms.append((start, dest, offset))
            all.add(start)
            all.add(dest)
        elif "between" in line:
            # SHOVEL is between F and C
            pib = line.index("is between")
            pand = line.index("and")
            label = line[:pib-1]
            ands = line.strip()[pib+11:]
            points = tuple( ands.split(' and '))
            betweens.append((label, points))
            all.add(points[0])
            all.add(points[1])
    return known, betweens, froms, all

def infer_offsets(known, froms):
    seen = set()
    qq = deque(froms)
    while qq:
        ff = qq.popleft()
        start_label, dest, offset = ff
        if start_label in known:
            start_pos = known[start_label]
            known[dest] = (start_pos[0] + offset[0], start_pos[1] + offset[1])
        else:
            if ff not in seen:
                seen.add(ff)
                qq.append(ff)

    return known

def infer_midpoints(known, betweens):
    seen = set()
    qq = deque(betweens)
    while qq:
        between = qq.popleft()
        label = between[0]
        if label in known:
            continue
        first_label, second_label = between[1]
        if first_label in known and second_label in known:
            first, second = known[first_label], known[second_label]
            diff = (abs(max(first[0], second[0])-min(first[0], second[0])),
                            abs(max(first[1], second[1])-min(first[1], second[1])))
            known[label] = (max(first[0], second[0]) - (diff[0] //2),
                           max(first[1], second[1]) - (diff[1] //2))
        else:
            if between not in seen:
                seen.add(between)
                qq.append(between)
    return known

def make_grid(known):
    max_x = max([x[0] for x in known.values()])
    min_x = min([x[0] for x in known.values()])
    max_y = max([x[1] for x in known.values()])
    min_y = min([x[1] for x in known.values()])
    dim_x = max_x - min_x
    dim_y = max_y - min_y
    rows = []
    for y in range(int(dim_y)):
        new_row = ['.']*dim_x
        rows.append(new_row)
    for label, pos in known.items():
        rows[pos[1]-min_y-1][pos[0]-min_x-1] = label
    return rows

def scale_grid(rows, factor):
    dim_x = len(rows[0])
    dim_y = len(rows)
    ndx, ndy = (dim_x//factor)+1, (dim_y//factor)+1
    for y in range(0, dim_y):
        scaled_row = ['.']*ndx
        for x in range(0, dim_x):

            if rows[y][x] != '.':
                scaled_row[x//factor] = rows[y][x][0]
        print(''.join(scaled_row))
    
def draw_pic(rows, known):
    rect_w = 10
    max_x = max([x[0] for x in known.values()])
    min_x = min([x[0] for x in known.values()])
    max_y = max([x[1] for x in known.values()])
    min_y = min([x[1] for x in known.values()])
    dim_x = max_x - min_x
    dim_y = max_y - min_y

    img = Image.new( 'RGB', (dim_x,dim_y), "white")
    draw = ImageDraw.Draw(img)
    for point in known.values():
        centre_x = point[0] - min_x-1
        centre_y = point[1] - min_y-1
        x0 = centre_x - (rect_w // 2)
        y0 = centre_y - (rect_w // 2)
        x1 = x0 + rect_w - 1
        y1 = y0 + rect_w - 1
        draw.rectangle([x0, y0, x1, y1], fill="red")
        print([x0, y0, x1, y1])
    img.save("day7.png")

def pt1(data):
    known, betweens, froms, all = parse(data)
    while len(known.keys()) < len(all):
        old_known_len = len(known.keys())
        known = infer_offsets(known, froms)
        known = infer_midpoints(known, betweens)
        known = infer_offsets(known, froms)
        if len(known.keys()) == old_known_len:
            break
    print("Shovel is at: %s" % str(known['SHOVEL']))
    #rows = make_grid(known) # no
    #scale_grid(rows, 23) # oof no
    #draw_pic(rows, known) # doesn't help as X is never found by this methood :( also it's not an x _pattern_ anyway

def pt2(data):
    known, betweens, froms, all = parse(data)
    symbols = []
    symbols.append(Real("X"))

    s = Solver()
    #s.set(unsat_core=True) #this works with assert_and_track and unsat_core for debugging
    pts = {} 
    def get_pt(name):
        if name not in pts:
            pts[name] = (Real(f"{name}_x"), Real(f"{name}_y"))
        return pts[name]

    for label, (x, y) in known.items():
        pt = get_pt(label)
        s.add(pt[0] == x)
        s.add(pt[1] == y)

    for i, (start, dest, offset) in enumerate(froms):
        p_dest = get_pt(dest)
        p_start = get_pt(start)
        s.add(p_dest[0] == p_start[0] + offset[0])
        s.add(p_dest[1] == p_start[1] + offset[1])
        #debug
        #s.assert_and_track(p_dest[0] == p_start[0] + offset[0], f"from_{i}_{start}_{dest}_x")
        #s.assert_and_track(p_dest[1] == p_start[1] + offset[1], f"from_{i}_{start}_{dest}_y")

    for i, (label, points) in enumerate(betweens):
        p_mid = get_pt(label)
        p1 = get_pt(points[0])
        p2 = get_pt(points[1])
        s.add(p_mid[0] == (p1[0] + p2[0]) / 2.0)
        s.add(p_mid[1] == (p1[1] + p2[1]) / 2.0)

    if s.check() == sat:
        model = s.model()
        print("Solution found!")
        ansx, ansy = pts["X"]
        print("X is at %d,%d" % (model[ansx].as_long(), model[ansy].as_long()))
    else:
        print("No solution exists (unsat)")
        #print("Conflicting rules:", s.unsat_core()) #debug

#data = "day7_ex.txt"
data = "day7_data.txt"
pt1(data)
pt2(data)