x = [9, 26, 50, 15, 2, 21, 36, 22, 32]
y = []

for i in range(11):
    y.append(None)

for i in x:
    #no hago hash() porque si n es un numero hash(n) = n
    m = i % 11
    while y[m] != None:
        m = (m + 1) % 11
    y[m] = i


    
print(y)
