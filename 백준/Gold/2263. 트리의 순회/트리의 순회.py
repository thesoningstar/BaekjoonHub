import sys
sys.setrecursionlimit(10**5)

def dfs(i_l,i_r,p_l,p_r):
    if i_l > i_r :return
    root = post[p_r]
    idx = inorder_idx[root]
    cnt = idx - i_l
    print(root, end = " ")
    dfs(i_l, idx-1, p_l, p_l+cnt-1)
    dfs(idx+1, i_r, p_l + cnt, p_r-1)

n = int(input())

inorder = [0] + list(map(int, input().split()))
post = [0] + list(map(int, input().split()))

inorder_idx = [0]*(n+1)
for i in range(1,n+1):
    inorder_idx[inorder[i]] = i
dfs(1,n,1,n)
