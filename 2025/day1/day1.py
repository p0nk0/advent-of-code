f = open("input.txt","r")

res = 0
cur = 50

for line in f.readlines():
    value = int(line[1:])
    if line[0] == 'R':
        new = cur + value        
        zeros = new // 100 - cur // 100
    else:
        new = cur - value
        zeros = -((-new) // 100) - ( -((-cur) // 100) ) # div rounds down, need opposite for negatives

    res += abs(zeros)
    
    new %= 100
    cur = new

print(res)