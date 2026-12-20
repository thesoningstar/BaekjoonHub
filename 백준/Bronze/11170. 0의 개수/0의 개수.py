t = int(input())

for _ in range(t):
    n, m = map(int, input().split())
    cnt = 0 
    for i in range(n,m+1):
        str_num = str(i)
        cnt += str_num.count('0')
    print(cnt)
    