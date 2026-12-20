n = int(input())
l= list(map(int,input().split()))


l.reverse()

#현재를 기준 유지 or 올리기 or 낮추기
l[0] = 1
for i in range(1, n):
    if l[i-1] < l[i]:
        l[i] = l[i-1]+1
result = sum(l)

print(result)