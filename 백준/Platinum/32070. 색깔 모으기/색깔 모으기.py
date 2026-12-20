import sys
sys.setrecursionlimit(10**5)
def find(x):
    if x == parent[x]:
        return x
    parent[x] = find(parent[x])
    return parent[x]

def union(a,b):
    a = find(a)
    b = find(b)
    if a == b: return
    parent[a] = b
    rank[b] += rank[a]

n = int(input())
#1.싸이클의 길이= 집합의 길이로 확인
#2.밑의 쌍이 2개 인지 확인.하나의 싸이클에서 밑이 2개이상이라면 x
parent = list(range(n+1))
rank = [1]*(n+1)
twin_c = [0]*(n+1)
cycle_twin = [0]*(n+1)
for i in range(n):
    a,b = map(int,input().split())
    union(a,b)
    twin_c[a] += 1
for i in range(1,n+1):
    if twin_c[i] == 2:
        x = find(i)
        cycle_twin[x]+=1
        

check = [False]*(n+1)
flag = False
cycle_cnt = 0
for i in range(1,n+1):
    x = find(i)
    if check[x] or rank[x] == 1:
        continue
    if cycle_twin[x] > 1:
        flag = True
        break
    cycle_cnt += rank[x]+1
    check[x] = True
    
if flag:
    print(-1)
else:
    print(cycle_cnt)


