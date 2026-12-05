from itertools import permutations, product
import functools

def main():
    #with open("day12_ex0.txt") as h0:
    with open("day12_data.txt") as h0:
        l0 = [x.strip() for x in h0.readlines()]
    #pt1(l0)
    pt2(l0)

def fits(s, check):
    # "....###", (1,1,3) -> False
    # "#.#.###", (1,1,3) -> True
    lens = []
    cont = False
    ll = 0
    for c in s:
        if c == ".":
            if cont:
                lens.append(ll)
                cont = False
            ll=0
        elif c == "#":
            ll+=1
            cont = True
    if cont:
        lens.append(ll)
    #print(lens)
    return lens == list(check)

def unfold(s0):
    ss0, ss1 = s0.split(' ')
    r0 = (ss0+'?')*5
    r1 = (ss1+",")*5
    return "%s %s" % (r0[:-1], r1[:-1])

@functools.cache 
def get_combos(seqlen, num):
    limited_combos = (i for i in product(['#','.'],repeat=seqlen) if (i.count('#')==num))
    return set(limited_combos)

def find_solutions(s0, t0):
    ls0 = list(s0)
    lt0 = [int(x) for x in t0.split(',')]
    p0 = [i for i, c in enumerate(s0) if c=="?"] # find all positions of '?'
    combos = get_combos(len(p0), sum(lt0) - s0.count('#'))
    #print(len(combos))
    found = []
    for com in combos:
        ns0 = ls0[:] #copy
        for idx, change in enumerate(p0):
            ns0[change] = com[idx]
        sns0 = "".join(ns0)
        if fits(sns0, lt0):
            found.append(sns0)
    if 1:
        print("%s %s: %d" % (s0, t0, len(found)))
    #print("done")
    return len(found)

def pt2(l0):
    total = 0
    for idx, line in enumerate(l0):
        unfolded = unfold(line)
        s0, t0 = unfolded.split(' ')
        total += recurse_method(s0,t0)
        if idx % 1 == 0:
            print("Progress %d/%d" % (idx+1, len(l0)))
    print("Part 2 result: %d" % total)

def pt1(l0):
    total = 0
    maxc0 = 0
    for idx, line in enumerate(l0):
        s0, t0 = line.split(' ')
        total += find_solutions(s0,t0)
        if idx % 100 == 0:
            print("Progress %d/%d" % (idx, len(l0)))
    print("Part 1 result: %d" % total)

@functools.cache #pointless!
def recurse_method_slow(pattern, groups):
    if type(groups) == type(""):
        groups = tuple([int(x) for x in groups.split(',')])
    if sum(groups) > pattern.count('#') + pattern.count('?'):
        return 0
    if sum(groups) < pattern.count('#'):
        return 0
    lp = list(pattern)
    if lp.count('?') == 0:
        if fits(lp, groups):
            return 1
        else:
            return 0
    else:
        qpos = lp.index('?')
        lp0, lp1 = lp[:], lp[:]
        lp0[qpos] = '#'
        lp1[qpos] = '.'
        found = recurse_method("".join(lp0), groups)
        found += recurse_method("".join(lp1), groups)
    #if found == 16:
    #    print("break")
    if found>0:
        print(found)
    return found

def recurse_method(pattern, groups):
    if type(groups) == type(""):
            groups = tuple([int(x) for x in groups.split(',')])
    @functools.cache
    def inner(pos, gpos, rl):
        # are we at end of string?
        if pos == len(pattern):
            if gpos == len(groups) and rl==0:
               return 1
            if gpos == len(groups)-1 and rl == groups[gpos]:
                return 1
            return 0
        # come back to this
        perms = 0
        if pattern[pos] == '?':
            chars = ['#', '.'] 
        else:
            chars = [pattern[pos]]
        for char in chars:
            if char == '#':
                perms += inner(pos+1, gpos, rl+1) 
            elif char == '.':
                if rl > 0:
                    if gpos < len(groups) and rl == groups[gpos]:
                        perms += inner(pos+1, gpos+1, 0)
                else:
                    perms += inner(pos+1, gpos, 0)
        return perms

    return inner(0,0,0)
    


if 1:
    n=recurse_method("???.###", "1,1,3")
    assert(n==1)
    assert(fits("#.#.###", (1,1,3)) == True)
    assert(fits("....###", (1,1,3)) == False)
    assert(fits(".#..###", (1,1,3)) == False)

    assert(find_solutions("???.###", "1,1,3")==1)
    assert(find_solutions("#.??..??...?##.", "1,1,3")==4)
    assert(find_solutions("?#?#?#?#?#?#?#?", "1,3,1,6") ==1)
    assert(find_solutions('.#?.#?.#?.#?.#', '1,1,1,1,1') == 1)
    assert(find_solutions('????.######..#####.', '1,6,5') == 4)
    assert(find_solutions('?###????????', '3,2,1') == 10)
    assert(find_solutions('????.??.????', '1,1,1,1') == 57)

    assert(unfold('.# 1') == '.#?.#?.#?.#?.# 1,1,1,1,1')
    assert(unfold('???.### 1,1,3') == '???.###????.###????.###????.###????.### 1,1,3,1,1,3,1,1,3,1,1,3,1,1,3')

    assert(recurse_method("#.?.#?#", (1,1,3)) == 1)
    assert(recurse_method("#.??..??...?##.", (1,1,3)) ==4)
    
    assert(recurse_method('?###????????', (3,2,1)) == 10)

    a = recurse_method('????????????????#.?', '2,7,3,1')
    b = find_solutions('????????????????#.?', '2,7,3,1')
    assert(a==b)

    assert(recurse_method('????.######..#####.', (1,6,5)) == 4)
    assert(recurse_method('????.??.????', (1,1,1,1)) == 57)

    #print(unfold("????.#...#... 4,1,1"))
    n=recurse_method("????.#...#...?????.#...#...?????.#...#...?????.#...#...?????.#...#...", (4,1,1,4,1,1,4,1,1,4,1,1,4,1,1))
    assert(n==16)
    assert(recurse_method('???.###????.###????.###????.###????.###', '1,1,3,1,1,3,1,1,3,1,1,3,1,1,3')==1)
    
    uf = unfold("????.######..#####. 1,6,5")
    uf0, uf1 = uf.split(' ')
    assert(recurse_method(uf0, uf1) == 2500)

    print("big one coming...")
    uf = unfold('.??..??...?##. 1,1,3')
    uf0, uf1 = uf.split(' ')
    assert(recurse_method(uf0, uf1) == 16384)
    print("tests passed!")


main()