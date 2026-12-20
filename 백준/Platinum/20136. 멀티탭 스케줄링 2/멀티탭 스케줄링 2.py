import heapq as hq


n, k = map(int,input().split())
l = list(map(int,input().split()))

num_positions = [[k+1]for i in range(k+1)]

for i in range(k-1,-1,-1):
    num = l[i]
    num_positions[num].append(i)

for i in range(k,0,-1):
    if len(num_positions[i]) >= 2:
        num_positions[i].pop()

multitab_hq = []
multitab = {}
idx = 0
while len(multitab) != n and idx != k:
    num = l[idx]
    if num not in multitab:
        multitab[num] = True
        hq.heappush(multitab_hq, (-num_positions[num].pop(),num))
    else:
        hq.heappush(multitab_hq, (-num_positions[num].pop(),num))
    idx += 1
change_cnt = 0

for i in range(idx, k):
    check_plug = l[i]
    if check_plug in multitab:
        hq.heappush(multitab_hq, (-num_positions[check_plug].pop(),check_plug))
    else:
        change_cnt += 1
        while multitab_hq[0][1] not in multitab:
            hq.heappop(multitab_hq)

        pair = hq.heappop(multitab_hq)
        del multitab[pair[1]]
        multitab[check_plug] = True
        hq.heappush(multitab_hq, (-num_positions[check_plug].pop(), check_plug))

print(change_cnt)

