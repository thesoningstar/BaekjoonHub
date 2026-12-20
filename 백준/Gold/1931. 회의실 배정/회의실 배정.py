import sys
input = sys.stdin.readline

n = int(input())

l = []
for i in range(n):
    temp = list(map(int,input().split()))
    l.append(temp)

l.sort(key=lambda x : (x[1], x[0]))

cnt = 0
end_time = 0

for i in l:
    if i[0] >= end_time:
        cnt+=1
        end_time = i[1]
print(cnt)