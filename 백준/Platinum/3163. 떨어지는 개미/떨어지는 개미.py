from collections import deque


def sol():
    n,l,k = map(int,input().split())

    leftout_time_l = []
    rightout_time_l = []
    id_l = deque()
    for i in range(n):
        location, id = map(int,input().split())
        id_l.append(id)
        if id < 0:
            time = location
            leftout_time_l.append(time)
        else:
            time = l - location
            rightout_time_l.append(time)

    leftout_time_l.sort(reverse=True)
    rightout_time_l.sort(reverse=True)
    # print(id_l)
    # print(leftout_time_l)
    # print(rightout_time_l)
    out_l = []

    while id_l:

        if not leftout_time_l:
            out_l.append(id_l.pop())
            rightout_time_l.pop()
            continue
        if not rightout_time_l:
            out_l.append(id_l.popleft())
            leftout_time_l.pop()
            continue

        if leftout_time_l[-1] == rightout_time_l[-1]:
            if id_l[0] < id_l[-1]:
                leftout_time_l.pop()
                out_l.append(id_l.popleft())
            else:
                rightout_time_l.pop()
                out_l.append(id_l.pop())
        elif leftout_time_l[-1] > rightout_time_l[-1]:
            rightout_time_l.pop()
            out_l.append(id_l.pop())

        else:
            leftout_time_l.pop()
            out_l.append(id_l.popleft())

    print(out_l[k-1])
t = int(input())



for i in range(t):
    sol()