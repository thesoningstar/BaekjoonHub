def check_cnt(r, c):
    for i in range(8):
        temp_r, temp_c = r + r_l[i], c + c_l[i]
        value = l[temp_r][temp_c]
        if value == "#":
            continue
        elif value == "0":
            return False
    return True

def make_mine(r,c):
    for i in range(8):
        temp_r, temp_c = r + r_l[i], c + c_l[i]
        value = l[temp_r][temp_c]
        if value == "#":
            continue
        l[temp_r][temp_c] = str(int(value)-1)

n = int(input())

l = [list(input()) for i in range(n)]


r_l = [-1,-1,-1,1,1,1,0,0]
c_l = [1,0,-1,1,0,-1,1,-1]


res = 0
for r in range(1,n-1):
    for c in range(1,n-1):
        if check_cnt(r,c):
            make_mine(r,c)
            res += 1

print(res)

