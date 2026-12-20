n = int(input())

x_l = []
y_l = []

for i in range(n):
    x,y = map(int, input().split())
    x_l.append(x)
    y_l.append(y)

area_x = max(x_l) - min(x_l)
area_y = max(y_l) - min(y_l)

area = area_x*area_y
print(area)