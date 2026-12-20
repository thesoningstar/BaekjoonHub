N, S = map(int, input().split())
l = list(map(int, input().split()))

start, end = 0, 0
sum_ = l[0]
ans = 100001

while True:
    if sum_ < S:
        end += 1
        if end == N: break
        sum_ += l[end]
    else:
        sum_ -= l[start]
        ans = min(ans, end - start + 1)
        start += 1

print(ans if ans != 100001 else 0)