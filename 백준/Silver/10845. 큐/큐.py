# push X: 정수 X를 큐에 넣는 연산이다.
# pop: 큐에서 가장 앞에 있는 정수를 빼고, 그 수를 출력한다. 만약 큐에 들어있는 정수가 없는 경우에는 -1을 출력한다.
# size: 큐에 들어있는 정수의 개수를 출력한다.
# empty: 큐가 비어있으면 1, 아니면 0을 출력한다.
# front: 큐의 가장 앞에 있는 정수를 출력한다. 만약 큐에 들어있는 정수가 없는 경우에는 -1을 출력한다.
# back: 큐의 가장 뒤에 있는 정수를 출력한다. 만약 큐에 들어있는 정수가 없는 경우에는 -1을 출력한다.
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
        return self.lst[(self.b_idx - 1 + self.MAXSIZE) % self.MAXSIZE]


que = Queue(10001)

n = int(input())

for _ in range(n):
    cmd = input().split()
    if cmd[0] == "push":
        que.push(cmd[1])
    elif cmd[0] == "back":
        res = que.back()
        print(res)
    elif cmd[0] == "front":
        res = que.front()
        print(res)
    elif cmd[0] == "pop":
        res = que.pop()
        print(res)
    elif cmd[0] == "size":
        res = que.size()
        print(res)
    elif cmd[0] == "empty":
        res = que.empty()
        print(res)
