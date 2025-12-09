a = 1
k = 0
l = 0
while a != 0:
    a = float(input())
    if a < l:
        k += 1
    l = a
print(k)