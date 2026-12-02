f = open("input.txt","r")

waypoints = list("roygbv")
distances = dict()
for i, char in enumerate(waypoints):
    distances[char] = i
print(distances)

program = list(f.readlines()[0])

# rearrange to be longest distance
# start with all the Rs, then all of the Vs, then Bs, then Gs, ...
counts = dict()
for point in program:
    counts[point] = counts.get(point, 0) + 1
print(counts)

newProgram = []
for char in "rvbgyo":
    newProgram.extend([char for _ in range(counts.get(char,0))])
print("".join(newProgram))

res = 0
cur = "r"
for point in newProgram:
    dist = distances[point] - distances[cur]
    if dist <=0: dist += 6

    # print("cur:", cur, "next:", point, "dist:", dist)
    res += dist
    cur = point


print(res)

