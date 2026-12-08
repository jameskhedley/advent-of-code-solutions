from collections import deque
#seed = "123456789" #hmmm...

seed = "abcde"
password_start = 60
password_length = 8

#seed = "bvkfpthd"
#password_start = 1392
#password_length = 16

def part1():
    n = 1
    pw = str(seed)
    while len(pw) < password_length+password_start:
        chars = pw[n-1:n+n-1]
        pw = pw + chars[::-1]
        #print(pw)
        n=n+1

    print(pw[password_start-1:password_start+password_length-1])

from line_profiler import profile
@profile
def part2():
    n, wid = 0, 1
    lhs = deque(list(seed))
    #lchars = ""
    rhs = []
    rpos = 0
    rposes = []
    while rpos <= password_start:
        if n%1000 == 0:
            print(n)
        prev_rhs = rhs[:]
        rposes.append(rpos)
        #for i in range(n,wid):
        #    lchars = ''.join((lchars, lhs[i]))
        #lchars.extend(lhs)
        #lchars = lhs[0:wid]
        lchars = []
        for i in range(0,wid):
            lchars.append(lhs[i])
        #lhs = lhs[1:] #slow
        lhs.popleft()
        rhs = lchars[::-1]
        rpos = len(lhs)+len(rhs)+n+1
        if len(lhs) < 12000000:
            lhs.extend(rhs)
            #lhs = lhs + rhs
        n+=1
        wid+=1
        
    combo = prev_rhs+rhs
    combo_start = rposes[-2]+1
    offset = password_start - combo_start
    pw = combo[offset:offset+password_length]
    print(n)
    print(len(lhs))
    print(''.join(pw))


#part1() #answer = dfkhtpfbdhtpvkpf
# 100000 450
# 1000000 1415
# 10000000 4500
# 100000000 13000
# 1000000000 40000
# 10000000000 120000
# 100000000000 360000
# 1000000000000 1000000
# 10000000000000 3000000
# 100000000000000 10000000
#
#password_start = password_start + 100000 # adding a zero roughly triples steps/substring length
#password_start = password_start + 100000000000000
#password_start = password_start + 10000000

#import cProfile
#cProfile.run('part2()')
part2()