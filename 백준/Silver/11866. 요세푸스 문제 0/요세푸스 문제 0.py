from collections import deque



n , k = map(int,input().split())
cnt = 0
deq = deque(list(range(1,n+1)))
seq = []
while len(deq) != 0 :
    cnt +=1
    temp = deq[0]
    if k == cnt:
        seq.append(temp)

        deq.popleft()
        cnt = 0
    else:
        deq.append(temp)
        deq.popleft()


print("<"+", ".join(map(str,seq))+">")