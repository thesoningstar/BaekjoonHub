def sol(a,b):
    for i in range(a,a+10):
        for j in range(b,b+10):
            l[i][j] = 1
l = [[0]*105 for i in range(105)]

n = int(input())
for i in range(n):
    a , b = map(int,input().split())
    sol(a,b)
# l에서 1의 개수를 카운팅
result = 0

for i in range(100):
    for j in range(100):
        result += l[i][j]
print(result)