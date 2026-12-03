def pt2(prog):
    map = list('roygbv')
    ans = 0
    nx = prog[0]
    nprog = ''
    kpos = 0
    while 1:
        if not prog:
            break
        counts = dict([(x,0) for x in set(prog)])
        for opt, _ in sorted(list(counts.items())):
            pos = kpos
            #if nx == opt:
            if 0:
                counts[opt] = len(map)
            else:
                steps = 0
                while 1:
                    pos = pos + 1 
                    pos = pos % (len(map))
                    steps += 1
                    if map[pos] == opt:
                        counts[opt] = steps
                        steps = 0
                        break
        
        nx, score = sorted(list(counts.items()), key=lambda x: x[1])[-1]
        nprog = nprog+nx
        ans+=score
        #kpos = pos
        print(counts)
        if prog:
            nx = prog.pop(prog.index(nx))
        else:
            break
    print(ans)
    print(nprog)
    return ans


        if next_pos[0] < len(grid[0]):
            next_pos = [next_pos[0]+1, next_pos[1]]
        else:
            next_pos = [0, next_pos[1]+1]

        next_right = (next_pos[0] + 1, next_pos[1])
        next_down = (next_pos[0], next_pos[1] + 1)
        next_diag = (next_pos[0] + 1, next_pos[1] + 1)
