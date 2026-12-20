def sol():
    n,a,b = map(int,input().split())
    lst = [list(input()) for i in range(n)]
    cnt = 0
    for i in range(n):
        for j in range(n):
            if lst[i][j] == "B":
                if i - b < 0 or j - a < 0:
                    return -1
                if lst[i-b][j-a] == "W":
                    return -1
                lst[i][j] = "K"
                lst[i-b][j-a] = "K"


    for i in range(n):
        for j in range(n):
            if lst[i][j] == "G":
                if a == 0 and b == 0:
                    cnt += 1
                    continue
                if i - b < 0 or j - a < 0:
                    cnt += 1
                    continue
                if lst[i-b][j-a] in ["K","G"]:
                    lst[i][j] = "A"
                    continue
                cnt += 1

            if lst[i][j] == "K":
                cnt += 1

    return cnt



t = int(input())

for _ in range(t):
    res= sol()
    print(res)