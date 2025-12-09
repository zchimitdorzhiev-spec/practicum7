k = []
for i in range(100, 1000):
    if i % 17 == 0:
        print(i, end=' ')
        k.append(i)
print()
print(len(k))