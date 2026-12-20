#a를 120 회전하는 함수
def rotation_a():
    global n
    t = []
    for i in range(n):
        t.append([0]*(i+1))
    for i in range(n):
        for j in range(n-i):
            t[j+i][i] = a[n-1-i][j]
    return t

def check_cnt():
    cnt = 0
    for i in range(n):
        for j in range(i+1):
            if a[i][j] != b[i][j]:
                cnt+=1
    return cnt

a = []
b = []
n = int(input())

for i in range(n):
    temp = list(map(int,input().split()))
    a.append(temp)
for i in range(n):
    temp = list(map(int,input().split()))
    b.append(temp)

result = []
for i in range(3):
    temp = check_cnt()
    result.append(temp)
    a = rotation_a()

for i in range(n):
    a[i].reverse()

for i in range(3):
    temp = check_cnt()
    result.append(temp)
    a = rotation_a()

print(min(result))