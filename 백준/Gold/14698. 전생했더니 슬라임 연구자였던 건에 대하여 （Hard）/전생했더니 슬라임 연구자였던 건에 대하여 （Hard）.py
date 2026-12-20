import heapq
import sys
T = int(sys.stdin.readline())


result_list = []
for _ in range(T):
    que = []
    result = 1
    n = int(sys.stdin.readline())
    arr = list(map(int,sys.stdin.readline().split()))
    for i in arr:
        heapq.heappush(que,i)
    # if n == 1:
    #     result_list.append(que[0]%1000000007)
    #     continue
    while len(que) != 1:
        a = que[0]
        heapq.heappop(que)
        b = que[0]
        heapq.heappop(que)
        k = a*b
        result *= k
        result %= 1000000007
        heapq.heappush(que,k)

    result_list.append(result)

print(*result_list)


