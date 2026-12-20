n = int(input())

l = [list(map(int,input().split())) for i in range(n)]

l.sort(key = lambda x : x[1])


k = s = l[0][1]

#끝나는 시간이 가장 짧은 학생
for i in l:
    if s < i[0]:
        s = i[0]
s -= k
print(s)