from itertools import product
from functools import cache

@cache
def calc(buttons, disp='0'):
    #disp = "0"
    disp_len = 4
    
    for button in buttons:
        old_disp = disp[:]
        chars = button.strip('[').strip(']')
        if len(chars) == 1: #digit
            if disp=="0":
                disp = chars
            else:
                disp = disp + chars
        elif chars[0] == '*':
            disp = str(int(disp) * int(chars[1]))
        elif chars[0] == '/':
            disp = str(int(disp) // int(chars[1]))
        elif chars[1:3] == '->':
            disp = disp.replace(chars[0], chars[3])
        elif chars == 'oct':
            disp = str(oct(int(disp))[2:])
        elif chars == 'bksp':
            disp = disp[:-1]
        if disp == '':
            disp = '0'
        if len(disp) > disp_len:
            disp = old_disp[:]
    return disp

def run(data, limit, rl=3):
    buttons = data.split(" ")
    nf = []    
    ans = 0
    longest = 3
    for target in range(1,limit):
        found = False
        for length in range(3,rl+1):
            for perm in product(buttons, repeat=length):
                disp = calc(perm)
                if int(disp) == target:
                    print('%d: %s' % (target, perm))
                    if length > longest:
                        longest = length
                    ans += target
                    found = True
                    break
            if found:
                break
        if not found:
            nf.append(target)
    print("longest: %d" % longest)
    return ans, nf

def pt1(buttons):
    ans, _ = run(buttons, 1000)
    print("Part 1 answer: %d" % ans)

def pt2(buttons):
    start = '0'
    seen = set([start])
    new = set([start])
    while new:
        new = set()
        for button in buttons.split(" "):
            for num in seen:
                disp = calc((button,), str(num))
                if disp not in seen:
                    new.add(disp)
            seen=seen.union(new)
        
    ans = sum([int(x) for x in seen])

    print("Part 2 answer: %d" % ans)

def test():
    disp0 = calc(tuple(['[9]', '[oct]', '[bksp']))
    disp1 = calc(tuple(['[9]', '[/2]', '[/2']))
    disp2 = calc(tuple(['[9]', '[*9]', '[bksp]']))
    disp3 = calc(tuple(['[9]', '[9]', '[oct]']))
    assert(calc(disp0) == "1")
    assert(calc(disp1) == "2")
    assert(calc(disp2) == "8")
    assert(calc(disp3) == "143")
    assert(calc(tuple([])) == '0')

    print('tests passed!')

def main():
    ex0 = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    data = "[bksp] [9] [2] [*5] [oct] [1->9] [0->3] [*9] [/2]"
    #pt1(ex0)
    pt1(data)
    #pt2(ex0)
    #pt2(data)

test()
main()