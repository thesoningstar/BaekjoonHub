def dfs(temp_st, index, n, cnt):
    global flag
    if cnt < 0:
        return
    if index == n and cnt == 0 and flag:
        print(temp_st)
        flag = False
        return
    if index == n:
        return

    if st[index] == "G":
        dfs(temp_st + "(", index + 1, n, cnt + 1)
        dfs(temp_st + ")", index + 1, n, cnt - 1)
    else:
        state = 1 if st[index] == "(" else -1
        dfs(temp_st + st[index], index + 1, n, cnt + state)


n = int(input())
st = input()
flag = True

dfs("",0,n,0)
