n,m,b = map(int,input().split())

board = []
for i in range(n):
    row = list(map(int, input().split()))
    board += row

small = min(board)
big = max(board)
ans_lst = []
for k in range(small, big+1):
    use_block = b
    time = 0
    for i in board:
        if k < i:
            use_block += (i-k)
            time += 2*(i-k)
    for i in board:
        if k > i:
            use_block -= (k-i)
            time += 1*(k-i)
    if use_block >= 0:
        ans_lst.append([time, k])

ans_lst.sort(key = lambda x : [x[0], -x[1]])
result_time, result_k = ans_lst[0]
print(result_time, result_k)



