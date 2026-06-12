x = [9, 26, 50, 15, 2, 21, 36, 22, 32]
y = []

for i in range(11):
    y.append([])
    for _ in range(6):
        y[i].append(None)

y = tuple(y)

for i in x:
    #no hago hash() porque si n es un numero hash(n) = n
    m = i % 11
    for idx, j in enumerate(y[m]):
        if j == None:
            y[m][idx] = i
            break


print("(") 
for i in y: 
    print(i)
print(")")
