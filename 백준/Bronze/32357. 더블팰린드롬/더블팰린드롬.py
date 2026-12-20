n = int(input())


l = [input() for i in range(n)]

cnt = 0

for txt in l:
    if txt == txt[::-1]:
        cnt+=1

print(cnt*(cnt-1))