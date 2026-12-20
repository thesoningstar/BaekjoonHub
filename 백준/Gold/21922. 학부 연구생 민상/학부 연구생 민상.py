def except_check(temp_r,temp_c):
    global r,c
    if temp_r < 0 or temp_r > r-1 or temp_c < 0 or temp_c > c-1:
        return False
    return True
def change_direction(k, d):
    if (k == 3 and d in [0,2]) or (k == 4 and d in [1,3]):
        return (d+1)%4
    else:
        return (d-1)%4

r, c = map(int,input().split())

r_dict = [-1,0,1,0]
c_dict = [0,1,0,-1]

l = [list(map(int,input().split()))for i in range(r)]

check_seat = [[False]*c for i in range(r)]
aircon_location = []

for i in range(r):
    for j in range(c):
        if l[i][j] == 9:
            aircon_location.append([i, j])

for T in range(len(aircon_location)):

    start_location = aircon_location[T]
    start_r, start_c = start_location[0],start_location[1]

    for d in range(4):
        direction = d
        cur_r, cur_c = start_r, start_c

        while True:

            if l[cur_r][cur_c] in [0,1,2,3,4,9]:
                check_seat[cur_r][cur_c] = True

            if l[cur_r][cur_c] == 2 and direction in [0,2] or l[cur_r][cur_c] == 1 and direction in [1,3]:
                break
            temp_r = cur_r + r_dict[direction]
            temp_c = cur_c + c_dict[direction]

            if except_check(temp_r,temp_c) == False or l[temp_r][temp_c] == 9: break

            cur_r,cur_c = temp_r, temp_c

            if l[cur_r][cur_c] in [3,4]:
                direction = change_direction(l[cur_r][cur_c],direction)

res = 0
for i in range(r):
    for j in range(c):
        res += int(check_seat[i][j])

print(res)





