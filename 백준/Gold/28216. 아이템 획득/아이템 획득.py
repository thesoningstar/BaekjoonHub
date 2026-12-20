import sys
input = sys.stdin.readline

def lower_bound(x, y, state):
    low = 0
    high = len(x_location[y]) - 1
    ans = -1
    while low <= high:
        mid = (low + high) // 2
        if state:
            if x_location[y][mid][0] >= x:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1
        else:
            if x_location[y][mid][0] <= x:
                ans = mid
                low = mid + 1
            else:
                high = mid - 1
    return ans
def lower_bound2(x, y,state):
    low = 0
    high = len(y_location[x]) - 1
    ans = -1
    while low <= high:
        mid = (low + high) // 2
        if state:
            if y_location[x][mid][0] >= y:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1
        else:
            if y_location[x][mid][0] <= y:
                ans = mid
                low = mid + 1
            else:
                high = mid - 1
    return ans


MAX = 200000 + 1
n, q = map(int, input().split())

x_prefix = [[0] for i in range(MAX)]
y_prefix = [[0] for i in range(MAX)]
x_location = [[] for i in range(MAX)]
y_location = [[] for i in range(MAX)]

check_lo = []

for i in range(n):
    a, b, w = map(int, input().split())
    x_location[b].append([a, w])
    y_location[a].append([b, w])

for i in range(MAX):
    x_location[i].sort()
    y_location[i].sort()

for i in range(MAX):
    for j, w in x_location[i]:
        x_prefix[i].append(x_prefix[i][-1] + w)
    for j, w in y_location[i]:
        y_prefix[i].append(y_prefix[i][-1] + w)

cur_x = 1
cur_y = 1
total = 0

for i in range(q):
    d, v = map(int, input().split())
    if d == 0:
        temp_x = cur_x + v
        temp_y = cur_y
        s = lower_bound(cur_x + 1, temp_y,True)
        e = lower_bound(temp_x, temp_y,False)
        if len(x_location[temp_y]) != 0:
            total += x_prefix[temp_y][e + 1] - x_prefix[temp_y][s]
    elif d == 1:
        temp_x = cur_x
        temp_y = cur_y + v
        s = lower_bound2(temp_x, cur_y + 1,True)
        e = lower_bound2(temp_x, temp_y,False)
        if len(y_location[temp_x]) != 0:
            total += y_prefix[temp_x][e + 1] - y_prefix[temp_x][s]
    elif d == 2:
        temp_x = cur_x - v
        temp_y = cur_y
        s = lower_bound(temp_x, temp_y,True)
        e = lower_bound(cur_x - 1, temp_y,False)
        if len(x_location[temp_y]) != 0:
            total += x_prefix[temp_y][e + 1] - x_prefix[temp_y][s]
    else:
        temp_x = cur_x
        temp_y = cur_y - v
        s = lower_bound2(temp_x, temp_y,True)
        e = lower_bound2(temp_x, cur_y - 1,False)
        if len(y_location[temp_x]) != 0:
            total += y_prefix[temp_x][e + 1] - y_prefix[temp_x][s]
    cur_x, cur_y = temp_x, temp_y

print(total)