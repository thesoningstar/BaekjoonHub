from collections import deque

n, w, l = map(int, input().split())

b_que = deque() #que = [[time, weight],[time, weight],[time, weight]]
lst = list(map(int,input().split()))
lst.reverse()

time = 0
total_weight = 0

while lst or b_que:
    time += 1
    for i in range(len(b_que)):
        b_que[i][0] += 1
    if b_que and b_que[0][0] > w:
        total_weight -= b_que[0][1]
        b_que.popleft()
    #b_que에 리스트의 맨 뒤가 올라갈 수 있다면 해당 트럭을 큐에 추가
    if lst and total_weight + lst[-1] <= l:
        total_weight += lst[-1]
        b_que.append([1,lst.pop()])

print(time)



