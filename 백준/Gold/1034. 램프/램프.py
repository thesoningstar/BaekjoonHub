
r,c = map(int,input().split())
board = []
ans_l = []
for i in range(r):
    temp = list(map(int, input()))
    board.append(temp)

ans_l = [0]
k = int(input())
for i in range(r):
    if board[i].count(0) <= k and (board[i].count(0)+k)%2==0:
        cnt = board.count(board[i])
        ans_l.append(cnt)
print(max(ans_l))
