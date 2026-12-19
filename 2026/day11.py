from collections import deque
from functools import cache
from itertools import chain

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
            steps[idx+1].add(acc)
            
    return acc

def do_op_exec(exp, acc):
    print(exp)
    ldict = {}
    exec('a = ' + exp, locals(), ldict)
    acc = ldict['a']
    return acc

#from line_profiler import profile
#@profile
#@cache
def do_op(exp, acc):
    min_poses = [i for i, letter in enumerate(exp) if letter == '-'][::-1]
    plus_poses = [i for i, letter in enumerate(exp) if letter == '+'][::-1]
    min_pos = min_poses[0] if min_poses else 0
    plus_pos = plus_poses[0] if plus_poses else 0
    if min_pos > 0:
        oper = '-'
        f,b = exp[0:min_pos], exp[min_pos+1:]
    elif plus_pos > 0:
        oper = '+'
        f,b = exp[0:plus_pos], exp[plus_pos+1:]
    else:
        raise RuntimeError('bad expression')
    
    if f.strip() == 'acc':
        num = int(b)
    else:
        num = int(f)
    if oper == '-':
        if f.strip() == 'acc':
            res = acc - num
        else:
            res = num - acc
    else:
        if f.strip() == 'acc':
            res = acc + num
        else:
            res = num + acc
    return res

#from line_profiler import profile
#@profile
def calc_rev(lines, acc, progress=False):
    vals = set([acc])
    revlines = []
    jj = 1
    for line in lines[::-1]:
        revlines.append((jj, line))
        jj+=1
    
    for (idx, line) in revlines:
        cond = None
        line = line.replace('acc = ', '')
        if ' if ' in line:
            exp, cond = line.strip().split(' if ')
        else:
            exp = line.strip()

        if cond: # branch
            cond = cond.strip('acc ')
            cond_num = int(cond[2:])

        if exp.startswith('acc'): 
            if '+' in exp and '-' in exp: #add neg (TODO always true in data?)
                rexp = exp.replace('-', '') # make it add pos
            else: # simple add
                rexp = exp.replace('+', '-') # make it subtract
        else: # minus acc
            rexp =exp #noop, somehow?
        nvals = []
        for acc in vals:
            if cond and cond.startswith('<'):
                if acc < cond_num: 
                    nvals.append(do_op(rexp, acc))
                else:
                    poss = do_op(rexp, acc)
                    if poss < cond_num:
                        nvals.append(poss)
                    nvals.append(acc)
            elif cond and cond.startswith('>'): #ref
                if acc > cond_num: 
                    nvals.append(do_op(rexp, acc))
                else:
                    poss = do_op(rexp, acc)
                    if poss > cond_num:
                        nvals.append(poss)
                    nvals.append(acc)
            elif not cond:
                nvals.append(do_op(rexp, acc))
        vals = set(nvals)
        #print(idx)
        print(vals)
        if progress:
            print("Line: %s len vals: %s min vals:%s max vals: %s" % (idx, len(vals), min(vals), max(vals)))
    return vals

class NumRange:
    def __init__(self, min, max) -> None:
        self.min = min
        self.max = max
    def __eq__(self, other):
        return self.min == other.min and self.max == other.max
    def __hash__(self):
        return hash((self.min, self.max))
    def __repr__(self):
        return "(%s:%s)" % (self.min, self.max)
    def __lt__(self, other):
        return self.min < other.min
    #def merge(self, other):

    # def addnum(self, num):
    #     if self.max < num > self.min:
    #         return False #already contained
    #     elif num

def to_range(vals):
    ranges = []
    vals.sort()
    rmin, rmax = 0,0
    for idx, val in enumerate(vals):
        if rmin == 0: rmin = val #start range
        if (idx == len(vals)-1) or (vals[idx+1] > val+1): #end range
            rmax = val
            ranges.append(NumRange(rmin,rmax))
            rmin, rmax = 0,0
            continue
    return ranges

def do_op_range(exp, arange):
    min_poses = [i for i, letter in enumerate(exp) if letter == '-'][::-1]
    plus_poses = [i for i, letter in enumerate(exp) if letter == '+'][::-1]
    min_pos = min_poses[0] if min_poses else 0
    plus_pos = plus_poses[0] if plus_poses else 0
    if min_pos > 0:
        oper = '-'
        f,b = exp[0:min_pos], exp[min_pos+1:]
    elif plus_pos > 0:
        oper = '+'
        f,b = exp[0:plus_pos], exp[plus_pos+1:]
    else:
        raise RuntimeError('bad expression')
    
    if f.strip() == 'acc':
        num = int(b)
    else:
        num = int(f)
    nvals = []
    for acc in range(arange.min, arange.max+1):
        if oper == '-':
            if f.strip() == 'acc':
                res = acc - num
            else:
                res = num - acc
        else:
            if f.strip() == 'acc':
                res = acc + num
            else:
                res = num + acc
        nvals.append(res)
    return to_range(nvals)

# def merge_ranges_retry(ranges):
#     while True:
#         old_len = len(ranges)
#         ranges = merge_ranges_inner(ranges)
#         len_ranges = len(ranges)
#         if len_ranges == old_len:
#             break
#     return ranges

def merge_ranges(ranges):
    nranges = []
    for arange in ranges:
        merged = False
        if not nranges:
            nranges.append(arange)
            continue
        else:
            xmerged = False
            #while nranges:
            #    xrange = nranges.pop()
            for xpos, xrange in enumerate(nranges):
                if xrange.min == arange.min and xrange.max == arange.max: #identical
                    nranges.append(xrange)
                    xmerged = True
                    break
                elif (xrange.min <= arange.min and xrange.max >= arange.max): #subset of existing
                    nranges.pop(xpos)
                    nranges.append(xrange)
                    xmerged = True
                    break
                elif (xrange.min < arange.min and xrange.max > arange.min) or (arange.min < xrange.min and arange.max > xrange.min):
                    nranges.pop(xpos)
                    nranges.append(NumRange(min(arange.min,xrange.min), max(arange.max,xrange.max)))
                    xmerged = True
                    break
                elif (xrange.max+1 == arange.min) or (arange.max == xrange.min-1):
                    nranges.pop(xpos)
                    nranges.append(NumRange(min(arange.min,xrange.min), max(arange.max,xrange.max)))
                    xmerged = True
                    break
                elif (xrange.max == arange.min) or (arange.max == xrange.min):
                    nranges.pop(xpos)
                    nranges.append(NumRange(min(arange.min,xrange.min), max(arange.max,xrange.max)))
                    xmerged = True
                    break
                elif xrange.min > arange.max or arange.min > xrange.max: #no overlap
                    continue
            if not xmerged:
                #nranges.append(xrange)
                pass
            else:
                merged = True
        if not merged:
            nranges.append(arange)
    return set(nranges)

def chop_range(arange, cond_num, oper):
    in_range = []
    out_range = []
    if oper == '>':
        if arange.max < cond_num: # r:(100:103) c: 104
            out_range = arange
        elif arange.min > cond_num: # r:(103:105) c: 102 
            in_range = arange # keep
        else:  # r:(101:105) c: 102 -> (103:105), (101,102)
            if cond_num < arange.max:
                in_range = NumRange(cond_num+1, arange.max)
            out_range = NumRange(arange.min, cond_num)
    elif oper == '<':
        if arange.min > cond_num: # r:(105:106) c: 104
            out_range = arange
        elif arange.max < cond_num: # r:(103:105) c: 106
            in_range = arange # keep
        else:  # r:(101:105) c: 103 -> (101:102), (103:105)
            if arange.min < cond_num:
                in_range = NumRange(arange.min, cond_num-1)
            out_range = NumRange(cond_num, arange.max)
    return in_range, out_range

def chop_ranges(ranges, cond_num, oper):
    in_ranges, out_ranges = [], []
    for arange in ranges:
        rin, rout = chop_range(arange, cond_num, oper)
        if rin:
            in_ranges.append(rin)
        if rout:
            out_ranges.append(rout)
    return in_ranges, out_ranges

def calc_rev_ranges(lines, acc, progress=False):
    ranges = [NumRange(acc,acc)]
    revlines = []
    jj = 1
    for line in lines[::-1]:
        revlines.append((jj, line))
        jj+=1
    
    for (idx, line) in revlines:
        cond = None
        line = line.replace('acc = ', '')
        if ' if ' in line:
            exp, cond = line.strip().split(' if ')
        else:
            exp = line.strip()

        if cond: # branch
            cond = cond.strip('acc ')
            cond_num = int(cond[2:])

        if exp.startswith('acc'): 
            if '+' in exp and '-' in exp: #add neg (TODO always true in data?)
                rexp = exp.replace('-', '') # make it add pos
            else: # simple add
                rexp = exp.replace('+', '-') # make it subtract
        else: # minus acc
            rexp =exp #noop, somehow? hint: involutions
        nvals = []
        if idx >= 6:
            print('break')
        for arange in ranges:
            if cond and cond.startswith('<'):
                rin, rout = chop_range(arange, cond_num, '<')
                if rin:
                    nvals.extend(do_op_range(rexp, rin))
                rposs = do_op_range(rexp, arange)
                pin, pout = chop_ranges(rposs, cond_num, '<')
                if pin:
                    nvals.extend(pin)
                if rout:
                    nvals.append(rout)
            elif cond and cond.startswith('>'):
                rin, rout = chop_range(arange, cond_num, '>')
                if rin:
                    nvals.extend(do_op_range(rexp, rin))
                rposs = do_op_range(rexp, arange)
                pin, pout = chop_ranges(rposs, cond_num, '>')
                if pin:
                    nvals.extend(pin)
                if rout:
                    nvals.append(rout)
            elif not cond:
                nvals.extend(do_op_range(rexp, arange))
        ranges = merge_ranges(nvals)
        print("%s: %s" % (idx, sorted(list(ranges))))
        #if progress:
            #print("Line: %s len vals: %s min vals:%s max vals: %s" % (idx, len(ranges), min(vals), max(vals)))
    return ranges

fn = 'day11_ex.txt'
#fn = 'day11_data.txt'
lines = parse_grid_from_file(fn)

def part1():
    acc = 2026
    for line in lines:
        acc = calc1(line, acc)
    print("part 1: %d" % acc)

def part2():
    #vals = calc_rev(lines[:40], 2026, progress=True)
    vals = calc_rev(lines, 2026, progress=True)
    print("part 2: %d" % len(vals))

KNOWN = {412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447,
    448, 449, 450, 455, 456, 459, 460, 463, 464, 469, 470, 471, 472, 477,
    478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507}

def testing(lines):
    from collections import defaultdict
    steps = defaultdict(set)
    #for num in [416, 456, 504]:
    #known = KNOWN
    known = [416]
    for num in known:
        for num in known:
            calc2(lines, num, True, steps)
        print(steps) # [20, 20, 10, 10, 6, 6, 3, 3, 2, 2, 1, 1]

def test():
    tlines = parse_grid_from_file('day11_ex.txt')
    vals = calc_rev(tlines, 2026)
    assert(len(vals)==40)
    assert(vals == KNOWN)
    assert(do_op('3937 - acc', 3938)==-1)
    assert(do_op('-23830 - acc', 20000)==-43830)
    mr0 = merge_ranges([NumRange(2389,2390), NumRange(2383,2384), NumRange(2393,2393), NumRange(2380,2380)])
    assert(mr0 == {NumRange(2389,2390), NumRange(2383,2384), NumRange(2393,2393), NumRange(2380,2380)})
    assert(list(merge_ranges([NumRange(1,4), NumRange(4,5)]))[0] == NumRange(1,5))
    assert(list(merge_ranges([NumRange(1,4), NumRange(2,4)]))[0] == NumRange(1,4))
    assert(list(merge_ranges([NumRange(1,3), NumRange(2,4)]))[0] == NumRange(1,4))
    assert(list(merge_ranges([NumRange(1,2), NumRange(3,4)]))[0] == NumRange(1,4))
    assert(list(merge_ranges([NumRange(3,4), NumRange(1,2)]))[0] == NumRange(1,4))
    tr0 = list(merge_ranges([NumRange(1,2), NumRange(4,5)]))
    assert(NumRange(1,2) in tr0 and NumRange(4,5) in tr0 and len(tr0) == 2)
    assert(list(merge_ranges([NumRange(1,4), NumRange(2,3)]))[0] == NumRange(1,4))
    assert(list(merge_ranges([NumRange(1,2), NumRange(3,4), NumRange(4,5)]))[0] == NumRange(1,5))
    assert(chop_ranges([NumRange(100,105)], 103, '>')[0] == [NumRange(104,105)])
    assert(chop_range(NumRange(100,105), 106, '>')[0] == [])
    assert(chop_ranges([NumRange(100,105)], 106, '<')[0] == [NumRange(100,105)])
    rin, rout = chop_ranges([NumRange(100,105)], 103, '<')
    assert(rin == [NumRange(100,102)])
    assert(rout == [NumRange(103,105)])
    rin, rout = chop_ranges([NumRange(2380,2381)], 2380, '>')
    assert(rin == [NumRange(2381,2381)])
    assert(rout == [NumRange(2380,2380)])
    print('tests passed!')

test()

#part1()
#part2()
#testing(lines)
#calc_rev_old(lines, 2026)
vals = calc_rev(lines, 2026, progress=False)
ranges = calc_rev_ranges(lines, 2026)
print(sorted(ranges))