def dfs(s_lst, idx):
    global cnt
    if idx == n:
        if s_lst and sum(s_lst) == s:
            cnt += 1
        return
    dfs(s_lst + [lst[idx]],idx+1)
    dfs(s_lst, idx+1)

n, s = map(int, input().split())
lst = list(map(int,input().split()))
cnt = 0
dfs([],0)
print(cnt)