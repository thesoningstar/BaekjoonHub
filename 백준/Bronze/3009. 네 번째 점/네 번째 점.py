
point = []
for i in range(3):
    point.append(list(map(int,input().split())))

h =[0]*100000
w = [0]*100000
for i in point:
    h[i[0]]+=1
    w[i[1]]+=1

print(h.index(1),w.index(1))

