def find(x):
    if x == p[x]:
        return x
    p[x] = find(p[x])
    return p[x]

#y = 나가는 정점.
def union(x,y):
    x = find(x)
    y = find(y)
    if x == y:
        check_cycle[y] = True
    p[x] = y

import sys 
input = sys.stdin.readline
sys.setrecursionlimit(10**6)
n = int(input())
p = list(range(n+1))
node_p = [0]+list(map(int,input().split()))

check_cycle = [False]*(n+1)
q_n = int(input())
query = [list(map(int, input().split())) for i in range(q_n)]

temp_node_p = node_p.copy()
for i in query:
    if i[0] == 2:
        temp_node_p[i[1]] = 0

for i in range(n+1):
    if temp_node_p[i] != 0:
        union(i,temp_node_p[i])

query.reverse()

stack = []

for i in query:
    if i[0] == 1:
        if check_cycle[find(i[1])]:
            stack.append("CIKLUS")
        else:
            stack.append(find(i[1]))
    else:
        union(i[1],node_p[i[1]])

while stack:
    print(stack.pop())



