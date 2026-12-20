n = int(input())
l = [int(input()) for i in range(n)]
big = max(l)
add_cnt = 0
for i in range(1,n):
    if l[i-1] < l[i]:
        add_cnt += l[i] - l[i-1]
        for j in range(i-1,-1,-1):
            if l[i] < l[j]:
                break
            l[j] = l[i]

add_cnt += big-l[-1]

print(add_cnt)
