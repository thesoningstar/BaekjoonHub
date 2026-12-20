def recursive_z(size, cur_r, cur_c):
    global total_cnt, r, c

    if cur_r == r and cur_c == c and size == 1:
        print(total_cnt)
        return
    # if size == 1:
    #     total_cnt += 1
    #     return
    if not(cur_r <= r < cur_r + size and cur_c <= c < cur_c + size):
        total_cnt += size*size
        return


    recursive_z(size//2, cur_r, cur_c)
    recursive_z(size//2, cur_r, cur_c+size//2)
    recursive_z(size//2, cur_r+size//2, cur_c)
    recursive_z(size//2, cur_r+size//2, cur_c+size//2)


n, r, c = map(int, input().split())

total_cnt = 0
recursive_z(2**n,0,0 )

