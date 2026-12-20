import sys
input = sys.stdin.readline

n, m, t = map(int,input().split())
m_time = [list(map(int,input().split())) for i in range(n)]

l = []
for i in range(m):
    a, b = map(int,input().split())
    a -= 1
    b -= 1
    a_time = m_time[a]
    b_time = m_time[b]
    temp = [max(a_time[0],b_time[0]),min(a_time[1],b_time[1])]
    if temp[0] < temp[1]:
        l.append(temp)

time_l = [0]*(t+1)

for i in l:
    time_l[i[0]] += 1
    time_l[i[1]] += -1

ans = 0
for i in range(t):
    ans += time_l[i]
    print(ans)