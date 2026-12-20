n = int(input())

l = list(map(int,input().split()))
num_cnt = [0,0,0,0]
for i in range(4):
    num_cnt[i] = l.count(i)

total = 0
k = min(num_cnt[0],num_cnt[3])
total += k*3
num_cnt[0] -= k
num_cnt[3] -= k
k = min(num_cnt[1],num_cnt[2])
total += k*3
num_cnt[1] -= k
num_cnt[2] -= k

k = min(num_cnt[0],num_cnt[2])
total += k*2
num_cnt[0] -= k
num_cnt[2] -= k

k = min(num_cnt[1],num_cnt[3])
total += k*2
num_cnt[1] -= k
num_cnt[3] -= k

k = min(num_cnt[1],num_cnt[0])
total += k
num_cnt[1] -= k
num_cnt[0] -= k

k = min(num_cnt[3],num_cnt[2])
total += k
num_cnt[3] -= k
num_cnt[2] -= k


print(total)