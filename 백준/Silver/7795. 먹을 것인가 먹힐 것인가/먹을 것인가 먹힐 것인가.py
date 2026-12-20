def sol():
    n, m = map(int,input().split())
    a = list(map(int,input().split()))
    b = list(map(int,input().split()))
    a.sort()
    b.sort()
    l_p = r_p = 0
    cnt = 0

    while True:
        if r_p == m:
            l_p += 1
            cnt += r_p
        elif a[l_p] > b[r_p]:
            r_p += 1
        else:
            l_p += 1
            cnt += r_p
        if l_p == n:
            break

    print(cnt)


t = int(input())

for _ in range(t):
    sol()