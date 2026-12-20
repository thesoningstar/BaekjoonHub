def find_cnt():
    global n,b,a
    l.sort()
    window = 0
    cnt = 0
    for i in range(a):
        window += l[i]//2
        cnt += 1
        if window > b:
            return cnt-1

    for i in range(n-a):
        if a == 0:
            window = window + l[i]
        else:
            window  = window + l[i]//2 + l[i+a]//2
        cnt += 1
        if window > b:
            return cnt-1
    return cnt



n,b,a = map(int, input().split())
l = list(map(int, input().split()))

res = find_cnt()
print(res)