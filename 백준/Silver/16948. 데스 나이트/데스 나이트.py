class Queue():
    def __init__(self, SIZE):
        self.MAXSIZE = SIZE
        self.lst = [0]*self.MAXSIZE
        self.f_idx = 0
        self.b_idx = 0
        self.cnt = 0

    def push(self, x):
        if (self.b_idx + 1) % self.MAXSIZE == self.f_idx:
            return -999  # Overflow condition
        self.lst[self.b_idx] = x
        self.b_idx = (self.b_idx + 1) % self.MAXSIZE
        self.cnt += 1

    def pop(self):
        if self.cnt == 0:
            return -1
        data = self.lst[self.f_idx]
        self.f_idx = (self.f_idx + 1) % self.MAXSIZE
        self.cnt -= 1
        return data

    def size(self):
        return self.cnt

    def empty(self):
        return 1 if self.cnt == 0 else 0

    def front(self):
        if self.cnt == 0:
            return -1
        return self.lst[self.f_idx]

    def back(self):
        if self.cnt == 0:
            return -1
        return self.lst[(self.b_idx - 1) % self.MAXSIZE]

n = int(input())

r1,c1,r2,c2 = map(int,input().split())
que = Queue(n*n + 5)
visit = {}
drc = [(-2, -1), (-2, +1), (0, -2), (0, +2), (+2, -1), (+2, +1)]

#초기 확산 위치 추가하기
que.push([r1, c1, 0])
visit[(r1,c1)] = True

#확산 시작~~~
res = -1
while not que.empty():
    r,c,step = que.pop()
    if (r,c) == (r2,c2):
        res = step
        break 
    for dr,dc in drc:
        t_r, t_c = r+dr, c+dc
        if t_r < 0 or t_r > n-1 or t_c < 0 or t_c > n-1:
            continue
        elif (t_r,t_c) in visit:
            continue
        que.push([t_r,t_c,step+1])
        visit[(t_r,t_c)] = True
print(res)

