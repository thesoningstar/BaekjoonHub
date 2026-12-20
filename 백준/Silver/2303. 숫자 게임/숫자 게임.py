n = int(input())


ans = []
for _ in range(n):
    cards = list(map(int, input().split()))
    d_lst = []
    for i in range(0,5-2):
        for j in range(i+1,5-1):
            for k in range(j+1, 5):
                s = cards[i] + cards[j] + cards[k]
                s %= 10
                d_lst.append(s)

    ans.append(max(d_lst))

big = max(ans)
res = 0
for i in range(n):
    if big == ans[i]:
        res = i

print(res + 1)