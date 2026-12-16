from collections import deque

def parse_grid_from_file(file):
    with open(file) as h0:
        lines = [x.strip() for x in h0.readlines()]
    return lines

def calc1(line, acc):
    cond = False
    ldict = {}
    temp = int(acc)
    if ' if ' in line:
        pt = line.split('acc = ')
        parts = pt[1].split(' if ')
        cond = True
    else:
        parts = line.split('acc = ')

    if cond:
        if '<' in parts[1]:
            if acc < int(parts[1].split('<')[1]):
                exec('a = ' + parts[0], locals(), ldict)
                temp = ldict['a']
        elif '>' in parts[1]:
            if acc > int(parts[1].split('>')[1]):
                exec('a = ' + parts[0], locals(), ldict)
                temp = ldict['a']

    else:
        if '-' in parts[1]:
            exec('a = ' + parts[1], locals(), ldict)
            temp = ldict['a']
        elif '+' in parts[1]:
            exec('a = ' + parts[1], locals(), ldict)
            temp = ldict['a']

    return temp

def calc2(lines, acc, debug=False, steps=None):
    for idx, line in enumerate(lines):
        old_acc = int(acc)
        cond = False
        ldict = {}
        if ' if ' in line:
            pt = line.split('acc = ')
            parts = pt[1].split(' if ')
            cond = True
        else:
            parts = line.split('acc = ')

        if cond:
            if '<' in parts[1]:
                if acc < int(parts[1].split('<')[1]):
                    exec('a = ' + parts[0], locals(), ldict)
                    acc = ldict['a']
            elif '>' in parts[1]:
                if acc > int(parts[1].split('>')[1]):
                    exec('a = ' + parts[0], locals(), ldict)
                    acc = ldict['a']
        else:
            if '-' in parts[1]:
                exec('a = ' + parts[1], locals(), ldict)
                acc = ldict['a']
            elif '+' in parts[1]:
                exec('a = ' + parts[1], locals(), ldict)
                acc = ldict['a']
        if debug:
            print("old: %d, new: %d, line: %d" % (old_acc, acc, idx+1))
        if steps is not None:
            #if idx == 11:
            #    print('break')
            steps[idx+1].add(acc)
            
    return acc

def calc_rev(lines, acc):
    vals = set([acc])
    revlines = []
    jj = 1
    for line in lines[::-1]:
        revlines.append((jj, line))
        jj+=1
    
    for (idx, line) in revlines:
        #if idx == 7:
        #    print('break')
        cond = None
        cond_num = 0
        ldict = {}
        if ' if ' in line:
            pt = line.split('acc = ')
            parts = pt[1].split(' if ')
            if '<' in parts[1]:
                cond_num = int(parts[1].split('<')[1])
                cond = '<'
            elif '>' in parts[1]:
                cond_num = int(parts[1].split('>')[1])
                cond = '>'
            else:
                raise RuntimeError('bad condition')
        else:
            parts = line.split('acc = ')

        if cond:
            if cond == '<' and min(vals) >= cond_num:
                vals.add(cond_num-1)
            elif cond == '>' and max(vals) <= cond_num:
                vals.add(cond_num+1)

            if '<' in parts[1]:
                if acc < int(parts[1].split('<')[1]):
                    nvals = []
                    while vals:
                        acc = int(vals.pop())
                        exec('a = ' + parts[0], locals(), ldict)
                        acc = ldict['a']
                        nvals.append(acc)
                    vals = set(nvals)
            elif '>' in parts[1]:
                if acc > int(parts[1].split('>')[1]):
                    nvals = []
                    while vals:
                        acc = int(vals.pop())
                        exec('a = ' + parts[0], locals(), ldict)
                        acc = ldict['a']
                        nvals.append(acc)
                    vals = set(nvals)
            #print('break')
        else:
            nvals = []
            while vals:
                acc = int(vals.pop())
                if '-' in parts[1] and not '+' in parts[1]:
                    pp = parts[1].split(' - ')
                    if pp[1].strip() == 'acc':
                        use = '-'.join([pp[0], 'acc'])
                    else:
                        use = parts[1].replace('-','+')
                elif '+' in parts[1]:
                    use = parts[1].replace('+','-')
                else:
                    raise RuntimeError('bad operator')
                exec('a = ' + use, locals(), ldict)
                acc = ldict['a']
                nvals.append(acc)
            vals = set(nvals)
        print(vals)  
    return vals
    
fn = 'day11_ex.txt'
#fn = 'day11_data.txt'
lines = parse_grid_from_file(fn)

def part1():
    acc = 2026
    for line in lines:
        acc = calc1(line, acc)
    print("part 1: %d" % acc)

def part2():
    nums = []
    #for i in range(-10000,10000):
    for i in range(400,600):
        res = calc2(lines, i)
        if res == 2026:
            nums.append(i)
    print(nums)
    print(len(nums))


def testing(lines):
    from collections import defaultdict
    from pprint import pprint
    steps = defaultdict(set)
    #for num in [416, 456, 504]:
    known = [412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447,
448, 449, 450, 455, 456, 459, 460, 463, 464, 469, 470, 471, 472, 477,
478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507]
    for num in known:
        calc2(lines, num, True, steps)
    print(steps) # [20, 20, 10, 10, 6, 6, 3, 3, 2, 2, 1, 1]

#part1()
#part2()
#testing(lines)
calc_rev(lines, 2026)
