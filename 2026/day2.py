

def pt1(prog):
    map = list('roygbv')
    pos = 0
    ans = 0
    nx = prog.pop(0)
    steps = 0
    while 1:
        pos = pos + 1 
        pos = pos % (len(map))
        steps += 1
        #print(map[pos])
        if map[pos] == nx:
            ans += steps
            #print(steps)
            steps = 0
            try:
                nx = prog.pop(0)
            except:
                break
    return(ans)

def distance(x, y):
    map = list('roygbv')
    if x == y:
        return len(map)
    pos = map.index(x)
    count = 0
    while 1:
        count += 1
        npos = pos+count
        npos = npos % len(map)
        if map[npos] == y:
            return count

def pt2(prog):
    map = list('roygbv')
    pos = 0
    nprog = []
    ans = 0
    prog_len = len(prog)
    while len(nprog) < prog_len:
        opts = sorted(list(set(prog)))
        scores = dict([(x,0) for x in opts])
        for opt in opts:
            scores[opt] = distance(map[pos], opt)
        nx, score = sorted(list(scores.items()), key=lambda x: x[1])[-1]
        nprog.append(nx)
        ans += score
        pos += score
        pos = pos % len(map)
        prog.pop(prog.index(nx))
    return ans

if 1:
    assert(pt1(list("obbvb") ) == 16)
    assert(pt1(list("roygbv") ) == 11)
    assert(pt1(list("vbgyor") ) == 30)
    assert(pt1(list("vvvvvv") ) == 35)

    assert(distance('r', 'r') == 6)
    assert(distance('r', 'o') == 1)
    assert(distance('r', 'b') == 4)
    assert(distance('y', 'v') == 3)
    assert(distance('g', 'r') == 3)
    assert(distance('v', 'r') == 1)

    assert(pt2(list('rybryb') ) == 32)

    assert(pt2(list('vrvbvg') ) == 33)
    assert(pt2(list('groovyyoyo') ) == 55)
    assert(pt2(list('roygbvroygbvroygbv') ) == 103)
    print("tests passed!")

data = "ovrvgogrovygooyoggoyyygvyvgogorygrggooyogyrrvggggroogggogrvvgggyvygvogrvvooovggryoooggorgogoygrrrrogvoooyovvvoorvyggyygrooogoooyygyygyvrrvyovgryvggvoryyogvvovyvgryorrrggovygvyvyorrogoroovvyoggyoyyoyovvgovoorgvrrrgooogvgvyrvvvoyyggyvgrvgvryyoyyryvggvrvoryogggogroogvygyorgyyyogrygogyyvoogrgvggoovvgoovygrggyoyrrvogooyrgygogygggogoyvyovoggryvogyovyorggggoggrygooyyooyyygryrvgogggovoororggyogorygggvyryrogoyovgyrvoygogoyvrvvyooyooogvoovvvyoogrroovorrgooggggggovrgoovooryvyyryrorvgvyrgrgrgooygygorogygggovyrvygogyygrrrgggygrooorgovygoryyoyoooyvgygvrvrvgoyoyogygrogyogrogoyvgoroggygvgvoroyvroyrgvoyorrorroygrgovgvooyrrvyrrvgvyovyyoryogrygrrgvygogvyrogvvogyovoygrgvoyggoogovyyygyvyroryrvvvyyyorvygooggrvggrryoyvrrrrgygyoroorgrygyrrgrvgovyoooygrroovyvogyvvvrgvryggyyggryoovyvygrryoroggvrygggoogogyvyrgoggrgoyorrggvgorgvorrorogrovvvoyyygogvggrovvyyvrooyygoygryrgrgrgyogvogoggyovovovrrygrvoogyvrgyvrryvyoyygvvyogyryroyrryvogvogvygyyrvgoovrgoogygyyvogoovorrgyyyyvgggvrovgooovvrororvvoyrvogvgovovryvgygoygogggggvgvygooyovyr"
print("part 1 answer: %d" % pt1(list(data)))
print("part 2 answer: %d" % pt2(list(data)))
