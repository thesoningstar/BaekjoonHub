def dfs(make_num, depth):
    if make_num > n:
        return
    else:
        ans_lst.append(make_num)
        
    for i in lst:
        dfs(make_num*10+i, depth+1)

n, k = map(int, input().split())
lst = list(map(int, input().split()))
ans_lst = []#정답 후보군
dfs(0,0)

res = max(ans_lst)
print(res)

