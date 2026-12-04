colours = list('roygbv')

def load(fn, join=False):
    with open(fn) as h0:
        raw = h0.readlines()
    lines = [line.strip() for line in raw]
    data = ''.join(lines) if join else lines
    return data

def solve(barcode):
    ll = list(barcode)
    match_length = 1

    while match_length <= len(barcode):
        groups = []
        start_pos = 0
        while start_pos < len(ll)-1:
            chars = []
            for i in range(start_pos, len(ll), match_length):
                chars.append(ll[i])
            start_pos += 1
            groups.append(chars)
        mg = []
        for gg in groups:
            check = set(gg) 
            if len(check) == 1:
                mg.append(True)
                continue
            if len(check) == 2 and '?' in check:
                mg.append(True)
                continue
            mg.append(False)
        if all(mg):
            break
        match_length += 1
        print(match_length)
    return(match_length)

if 1:
    assert solve("rgbrgbrgbr") == 3
    assert solve("?rv") == 2
    assert solve("o??v???y") == 5
    assert solve("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r") == 16
    print("tests passed!")

def main():
    ans = 0
    #data = load('day4_ex.txt')
    data = load('day4_data.txt')
    for line in data:
        x = solve(line)
        #print("%s %d" % (line, x))
        ans += x
    print("Part 1 answer: %s" % ans)
    data = load('day4_data.txt', join=True)
    ans = solve(data)
    print("Part 2 answer: %s" % ans)
main()