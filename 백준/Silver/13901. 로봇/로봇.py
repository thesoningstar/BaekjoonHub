r, c = map(int, input().split())

board = [[' ']*c for i in range(r)]

k = int(input())

for i in range(k):
    dr,dc = map(int, input().split())
    board[dr][dc] = "x"


sr, sc = map(int, input().split())
direction_lst = list(map(lambda x : int(x)-1 , input().split()))
drc = [(-1,0), (1,0), (0,-1), (0,1)]
d = 0

board[sr][sc] = "o"
running = True
cnt = 0
while cnt < 4:
    dr,dc = drc[direction_lst[d]]
    temp_r, temp_c = sr + dr, sc + dc

    if temp_r < 0 or temp_r >= r or temp_c < 0 or temp_c >= c:
        d = (d+1)%4
        cnt += 1
        continue
    elif board[temp_r][temp_c] == "x" or board[temp_r][temp_c] == "o":
        d = (d+1)%4
        cnt += 1
        continue

    sr, sc = sr + dr, sc + dc
    board[sr][sc] = "o"
    cnt = 0
# print(*board, sep = "\n")
print(sr,sc)