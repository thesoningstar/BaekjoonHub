# 선수들 중 뭐(anj)라는 이름을 가진 사람이 있으면 "뭐야;"를, 없으면 "뭐야?"를 출력한다.

n = int(input())
f = False
for i in range(n):
    k = input()
    if "anj" == k:
        f = True

if f:
    print("뭐야;")
else:
    print("뭐야?")
