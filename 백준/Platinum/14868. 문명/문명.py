from collections import deque
import sys

def find(x):
    if x == parent[x]:
        return x
    parent[x] = find(parent[x])
    return parent[x]

def union(a, b, year):
    a = find(a)
    b = find(b)
    if a == b:
        return
    parent[a] = b
    rank[b] += rank[a]
    if rank[b] == k:
        print(year)
        sys.exit(0)

n, k = map(int, input().split())
dxy = [(-1,0),(0,1),(1,0),(0,-1)]
l = [[-1]*n for _ in range(n)]
parent = list(range(k))
rank = [1]*k
que = deque()

# 초기 배치 + 초기 인접 union
for i in range(k):
    x, y = map(int, input().split())
    x -= 1; y -= 1
    l[x][y] = i
    for dx, dy in dxy:
        tx, ty = x + dx, y + dy
        if 0 <= tx < n and 0 <= ty < n and l[tx][ty] != -1:
            union(i, l[tx][ty], 0)
    que.append((x, y, 0))  # 초기 year=0

# BFS 확장
while que:
    x, y, year = que.popleft()
    civ = l[x][y]

    for dx, dy in dxy:
        nx, ny = x + dx, y + dy
        if not (0 <= nx < n and 0 <= ny < n):
            continue

        if l[nx][ny] == -1:
            # 빈 칸이면 점령
            l[nx][ny] = civ

            # 점령 직후 주변과 union 체크 (핵심)
            for ddx, ddy in dxy:
                ax, ay = nx + ddx, ny + ddy
                if 0 <= ax < n and 0 <= ay < n and l[ax][ay] != -1:
                    union(civ, l[ax][ay], year + 1)

            que.append((nx, ny, year + 1))

        else:
            # 이미 점령된 칸이면 "만남"만 처리
            union(civ, l[nx][ny], year)