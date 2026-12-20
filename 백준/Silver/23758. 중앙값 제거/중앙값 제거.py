n = int(input())
l = list(map(int,input().split()))
l.sort()
l = l[:(n-1)//2+1]
#l 에 있는 모든 수에 2씩 나누어 전부 1이 될때
cnt = 0
for i in l:
    binary = 1
    while 2**binary <= i:
        binary += 1
    binary -= 1
    cnt += binary

print(cnt+1)

