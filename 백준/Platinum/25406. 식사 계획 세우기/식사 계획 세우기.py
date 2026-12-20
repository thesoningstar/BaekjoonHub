#투포인터 + heap
import heapq as hq

def check_heap():
    while -max_heap[0][0] != num_cnt[max_heap[0][1]]:
        pair = hq.heappop(max_heap)#[cnt, num]
        pair[0] = -num_cnt[pair[1]]
        hq.heappush(max_heap, pair)


n = int(input())

lst = list(map(int, input().split()))

ans_l = []
num_location = {}
num_cnt = {}
total = n

for i in range(n):
    if lst[i] in num_location:
        num_location[lst[i]].append(i)
        num_cnt[lst[i]] += 1
    else:
        num_location[lst[i]] = [i]
        num_cnt[lst[i]] = 1
for key in num_location.keys():
    num_location[key].sort(reverse = True)

max_heap = []
for key,val in num_cnt.items():
    hq.heappush(max_heap,[-val, key])

if -max_heap[0][0] > total-(-max_heap[0][0])+1:
    print(-1)
else:
    af_num = -1
    right = 1
    left = 0
    while total > 0:
        #사용한 값이 있다면 heap를 갱신한다리.
        check_heap()
        if lst[left] == -1:
            left+=1
            continue
        max_cnt = -max_heap[0][0]
        if max_cnt > total - max_cnt:
            ans_l.append(num_location[max_heap[0][1]].pop())
            lst[ans_l[-1]] = -1
            num_cnt[max_heap[0][1]] -= 1
            af_num = max_heap[0][1]
        else:
            if af_num != lst[left]:
                num_cnt[lst[left]] -= 1
                ans_l.append(num_location[lst[left]].pop())
                af_num = lst[left]
                left += 1
            else:
                if right <= left: right = left+1
                while right < n and (af_num == lst[right] or lst[right] == -1):
                    right += 1
                num_cnt[lst[right]] -= 1
                ans_l.append(num_location[lst[right]].pop())
                af_num = lst[right]
                lst[right] = -1
        total -= 1

    ans_l = list(map(lambda x : x+1, ans_l))
    print(*ans_l)

