
n,m = map(int, input().split())

board = [list(map(int,input().split()))for i in range(n)]

lst = []

for i in range(m):
    k = 0
    for j in range(n):
        k += board[j][i]
    lst.append(k)
# print(lst)
a = int(input())
window = sum(lst[:a])
res = [window]

for i in range(m-a):
    window += -lst[i] + lst[i+a]
    res.append(window)

print(max(res))
