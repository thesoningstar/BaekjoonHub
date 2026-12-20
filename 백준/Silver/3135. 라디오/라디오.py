a, b = map(int,input().split())
n = int(input())
l = [int(input()) for i in range(n)]


channel_cnt = []
channel_cnt.append(abs(a-b))

for i in l:
    channel_cnt.append(abs(i-b)+1)
res = min(channel_cnt)

print(res)
