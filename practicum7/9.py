N, K, R = map(int, input().split())
k = 1
while R - N > 0:
    N += N * K * 0.01
    k += 1
print(k)