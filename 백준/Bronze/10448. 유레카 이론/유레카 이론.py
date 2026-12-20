tn = []

n = 0
cnt = 0
while True:
    cnt+=1
    t = cnt*(cnt+1)//2
    if t > 1000:
        break
    tn.append(t)

k = int(input())

for _ in range(k):
    t = int(input())
    f = 0
    for i in range(44):
        for j in range(44):
            for k in range(44):
                if t== tn[i]+tn[j]+tn[k]:
                    f = 1
    print(f)
