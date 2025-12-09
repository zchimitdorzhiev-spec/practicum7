a = int(input())
k = 0
while a > 1:
    if a % 1 != 0:
        a = int(a) + 1
    a /= 2
    k += 1
print(k)