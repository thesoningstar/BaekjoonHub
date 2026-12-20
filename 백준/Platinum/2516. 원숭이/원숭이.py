int_n = lambda s : int(s)-1

n = int(input())

l = []
s = [False]*n

for i in range(n):
    temp = list(map(int_n,input().split()))
    l.append(temp[1:])

# print(l)
#양쪽에 앙숙관계가 2개 이상이라면 다른 쪽으로 이동한다.
#최소의 우리는 a
while True:
    flag = False
    for i in range(n):
        b_cnt = 0
        for j in l[i]:
            if s[j]: b_cnt += 1

        a_cnt = len(l[i]) - b_cnt

        if a_cnt > b_cnt and s[i] == False:
            s[i] = True
            flag = True
        elif a_cnt < b_cnt and s[i] == True:
            s[i] = False
            flag = True

    if not flag:break




a = []
b = []
for i in range(n):
    if s[i]:
        a.append(i+1)
    else:
        b.append(i+1)

print(len(a),*a)
print(len(b),*b)

