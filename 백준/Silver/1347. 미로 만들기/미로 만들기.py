

n = int(input())


cur_r = 50
cur_c = 50

board = [["#"]*101 for i in range(101)]
board[cur_r][cur_c] = "."

direction_rc = [(-1,0), (0, 1), (1, 0),(0, -1) ]
cur_d = 2

command = input()

for cmd in command:
    if cmd == "F":
        dr,dc = direction_rc[cur_d]
        cur_r += dr
        cur_c += dc
    elif cmd == "R":
        cur_d = (cur_d+1)%4
    elif cmd == "L":
        cur_d = (cur_d-1)%4

    board[cur_r][cur_c] = "."

r_l, c_l = [],[]
for i in range(101):
    for j in range(101):
        if board[i][j] == ".":
            r_l.append(i)
            c_l.append(j)

r_min, r_max = min(r_l), max(r_l)
c_min, c_max = min(c_l), max(c_l)

for i in range(r_min, r_max+1):
    for j in range(c_min, c_max+1):
        print(board[i][j], end = "")
    print()