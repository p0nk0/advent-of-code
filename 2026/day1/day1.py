f = open("test.txt","r")

values = dict()
for line in f.readlines():
    value = int(line)
    values[value] = values.get(value, 0) + 1

print(values)

top = list(values.keys())
top.sort(key=lambda x: values[x], reverse=False)

print(top)

res = 1
for i in range(3):
    print(top[i])
    res *= top[i]

print(res)

