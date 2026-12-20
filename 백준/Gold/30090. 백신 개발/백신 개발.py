def check_same(a,b):

    small_len = min(len(a), len(b))
    same = 0
    for i in range(small_len):
        if a[-i-1:] == b[:i+1]:
            same = i+1

    return a+b[same:]

def backtracking(t_l):
    global n, small
    if len(t_l) == n:
        a = l[t_l[0]]

        for i in range(1,n):
            a = check_same(a, l[t_l[i]])
        small = min(small, len(a))
        return

    for i in range(n):
        if check[i]:
            continue
        check[i] = True
        backtracking(t_l+[i])
        check[i] = False

small = 987654321
n = int(input())

l = []
for i in range(n):
    l.append(input())

check = [False]*n
backtracking([])

result = small
print(result)
