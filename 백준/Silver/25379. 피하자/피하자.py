import sys

input = sys.stdin.readline

n = int(input())
l = list(map(int,input().split()))
result = []

odd_cnt = 0
move_cnt = 0
for i in l:
    if i % 2 == 0:
        move_cnt += odd_cnt
    else:
        odd_cnt +=1
result.append(move_cnt)

odd_cnt = 0
move_cnt = 0
for i in l:
    if i % 2 == 1:
        move_cnt += odd_cnt
    else:
        odd_cnt +=1
result.append(move_cnt)

l.reverse()

odd_cnt = 0
move_cnt = 0
for i in l:
    if i % 2 == 0:
        move_cnt += odd_cnt
    else:
        odd_cnt +=1
result.append(move_cnt)

odd_cnt = 0
move_cnt = 0
for i in l:
    if i % 2 == 0:
        move_cnt += odd_cnt
    else:
        odd_cnt +=1
result.append(move_cnt)

print(min(result))