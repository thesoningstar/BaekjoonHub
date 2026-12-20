n = int(input())
que = list(map(int, input().split()))

que_set = set(que)

cnt = len(que) - len(que_set)

print(cnt)