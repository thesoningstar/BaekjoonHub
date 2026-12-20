def ccw(x1,y1,x2,y2,x3,y3):
    return (x1*y2 + x2*y3 + x3*y1) - (x2*y1+ x3*y2 + x1*y3)

p_list = []

for i in range(3):
    p_list.append(list(map(int,input().split())))

result = ccw(p_list[0][0],p_list[0][1],p_list[1][0],p_list[1][1],p_list[2][0],p_list[2][1])

if result < 0:
    print(-1)
elif result > 0:
    print(1)
else:
    print(0)