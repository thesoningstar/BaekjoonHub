
graph = [[0,0] for i in range(30)]

def preorder(q,n):
    if n == -18 or n == 0:
        return
    print(chr(n + 64), end="")
    preorder(n,graph[n][0])
    preorder(n,graph[n][1])


def inorder(q,n):
    if n == -18 or n == 0:
        return
    inorder(n,graph[n][0])
    print(chr(n+64),end = "")
    inorder(n,graph[n][1])


def postorder(q,n):
    if n == -18 or n == 0:
        return
    postorder(n,graph[n][0])
    postorder(n,graph[n][1])
    print(chr(n+64),end = "")

n = int(input())

for i in range(n):
    n, l, r = input().split()
    n = ord(n) - ord("A") + 1
    l = ord(l) - ord("A") + 1
    r = ord(r) - ord("A") + 1
    graph[n][0] = l
    graph[n][1] = r

preorder(0,1)
print()
inorder(0,1)
print()
postorder(0,1)