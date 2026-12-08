d = {
    'r': 6,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
}

prog = [d[x] for x in (open("1.in").readline().strip())]
prog = sorted(prog, reverse=True)
print(prog)

prev = 0
sum = 0
for char in prog:
    n = char if char <=5 else 0
    diff = (n-prev)
    if (diff <=0):
        sum += 6 + diff
    else:
        sum += diff
    prev = n
print (sum)
