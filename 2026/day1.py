from collections import Counter
from math import prod
ex = 1

def get_data():
    if ex:
        h0 = open("./day1_ex.txt")
    else:
        h0 = open("./day1_data.txt")
    return [int(x) for x in h0.readlines() if x]

def pt1(data):
    cc = Counter(data)
    mc = cc.most_common(3)
    ans = prod([x[0] for x in mc])
    print(ans)

def pt2(data):
    cc = Counter(data)
    lc = cc.most_common()[-3:]
    ans = prod([x[0] for x in lc])
    print(ans)

def main():
    l0 = get_data()
    pt1(l0)
    pt2(l0)

def pt1_one_liner():
    print(prod([x[0] for x in Counter([int(x) for x in open("./day1_data.txt").readlines() if x]).most_common(3)]))
    
main()
#pt1_one_liner()
