
def recur(depth, k ,str_num):
    if depth == k:
        num = int(str_num)
        if num not in d:
            d.append(num)
        return
    for i in range(n):
        if check[i]: continue
        check[i] = True
        recur(depth+1, k, str_num + str(lst[i]))
        check[i] = False
d = []
n = int(input())
check = [False]*(n+1)
k = int(input())
lst = [int(input()) for i in range(n)]
recur(0, k,"")
# print(d)
result = len(d)
print(result)
