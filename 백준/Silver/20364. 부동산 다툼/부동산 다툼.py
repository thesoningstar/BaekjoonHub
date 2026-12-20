n, q = map(int, input().split())

tree = [False]*(n+1)

for i in range(q):
    k = int(input())
    flag = 0
    check_k = k
    while check_k != 1:
        if tree[check_k]:
            flag = check_k
        check_k//=2
    if flag!=0:
        print(flag)
    else:
        print(0)
        tree[k] = True
