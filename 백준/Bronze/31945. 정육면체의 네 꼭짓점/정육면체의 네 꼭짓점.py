def is_one_side(t):
    t.sort()
    check_l = [[0,1,4,5],[2,3,6,7],[1,3,5,7],[0,2,4,6],[0,1,2,3],[4,5,6,7]]

    if t in check_l:
        return True
    else:
        return False

t = int(input())

for i in range(t):
    l = list(map(int,input().split()))
    res = is_one_side(l)

    if res:
        print("YES")
    else:
        print("NO")