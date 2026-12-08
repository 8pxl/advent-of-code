prog = open("1.in").readline().strip()
d = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
}
prev = 0
sum = 0
for char in prog:
    n = d[char]
    diff = (n-prev)
    if (diff <=0):
        sum += 6 + diff
    else:
        sum += diff
    prev = n
print (sum)
