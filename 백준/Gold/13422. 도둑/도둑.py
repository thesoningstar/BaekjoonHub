

def sol():
    n, m, k = map(int,input().split())
    l = list(map(int,input().split()))
    window = sum(l[:m])
    cnt = 0
    if window < k:
        cnt += 1
    if n == m:
        return cnt
    for i in range(1,n):
        s, e = i-1, (i+m-1)%n
        window += -l[s] + l[e]
        if k > window:
            cnt += 1
    return cnt

t = int(input())

for i in range(t):
    res = sol()
    print(res)