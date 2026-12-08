d = {}
p1 = False
for x in open("1.in").readlines():
    x = int(x)
    if (x not in d):
        d[x] = 1
    else:
        d[x] += 1
d = list(sorted(d.items(), key = lambda item: item[1], reverse = p1))
res = 1
for i in range(3):
    res *= d[i][0]
print(res)
