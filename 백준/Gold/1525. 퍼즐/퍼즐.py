from collections import deque,defaultdict


def make_key(temp_l):

    st = ""
    for i in range(3):
        for j in range(3):
            st+= str(temp_l[i][j])
    return st

def make_list(st):
    t_l = []
    for i in range(3):
        t = []
        for j in range(3):
            t.append(int(st[i*3+j]))
        t_l.append(t)
    return t_l

def bfs():
    result = "123456780"
    que = deque()
    check = defaultdict(bool)
    st = make_key(l)

    que.append([st,0])
    check[st] = True
    dict_r = [0,0,1,-1]
    dict_c = [1,-1,0,0]

    while que:
        cur,cnt = que.popleft()
        if cur == result:
            return cnt
        cur_l = make_list(cur)
        for r in range(3):
            for c in range(3):
                for i in range(4):
                    temp_r = r + dict_r[i]
                    temp_c = c + dict_c[i]
                    if temp_r >=3 or temp_c >= 3 or temp_c < 0 or temp_r < 0:
                        continue


                    if cur_l[temp_r][temp_c] == 0:
                        temp_l = []
                        for k in range(3):
                            t  = cur_l[k][:]
                            temp_l.append(t)

                        # print(cur_l, temp_r, temp_c)
                        # print(temp_l)
                        temp_l[r][c],temp_l[temp_r][temp_c] = temp_l[temp_r][temp_c],temp_l[r][c]

                        st = make_key(temp_l)
                        if check[st] == True:
                            continue

                        que.append([st,cnt+1])
                        check[st] = True

    return -1




l = []
for i in range(3):
    temp = list(map(int,input().split()))
    l.append(temp)
res = bfs()

print(res)