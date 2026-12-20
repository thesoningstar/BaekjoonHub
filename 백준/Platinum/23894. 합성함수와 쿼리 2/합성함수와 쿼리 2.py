import sys
sys.setrecursionlimit(200002)
# 9
# 2 3 4 5 2 7 8 9 1
def make_sparse(n):
    for i in range(30):
        temp = [0]
        for j in range(1,n+1):
            temp.append(sparse_table[-1][sparse_table[-1][j]])
        sparse_table.append(temp)

def dfs(n, v):
    if check[n]:
        return
    check[n] = True
    node_level[n] = v
    for i in graph[n]:
        dfs(i, v+1)

def sparse_moving(n,x):
    for i in range(0,31):
        if n & 1 <<i:
            x = sparse_table[i][x]
    return x

def get_qurey(n , x):
    global root_node
    if  node_level[x] >= n or node_level[x] == 0:
        ans = sparse_moving(n,x)
    else:
        n -= node_level[x]
        x = root_node
        n-=1
        if n == 0 or x == 1:
            return x
        if node_level[x] == 0:
            ans = sparse_moving(n,x)
        else:
            n %= (node_level[x]+1)
            ans = sparse_moving(n,x)

    return ans

n = int(sys.stdin.readline())
l = list(map(int,sys.stdin.readline().split()))
sparse_table = [[0]+l]
check = [False]*(n+1)
node_level = [0]*(n+1)
graph = []# 역방향 그래프
root_node = 0


for i in range(n+1):
    graph.append([])
for i in range(n):
    if i == 0:
        root_node = l[i]
    graph[l[i]].append(i+1)
make_sparse(n)
dfs(1,0)
t= int(sys.stdin.readline())


for _ in range(t):
    qurey = list(map(int,sys.stdin.readline().split()))
    if qurey[0] == 1:
        root_node = qurey[1]
    else:
        if qurey[2] == 1:
            qurey[2] = root_node
            qurey[1] -=1
            if qurey[2] == 1:
                print(1)
                continue
        result = get_qurey(qurey[1],qurey[2])
        print(result)

