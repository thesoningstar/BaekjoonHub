import sys
input  = sys.stdin.readline
sys.setrecursionlimit(10**5)
def init(node, start, end):
    # print(segment_tree)
    if start == end:
        segment_tree[node] = start
        return start

    mid = (start + end)//2
    bf = init(node*2,start,mid)
    af = init(node*2+1,mid+1,end)

    segment_tree[node] = bf if arr[bf] <=  arr[af] else af

    return segment_tree[node]


def query(node,start,end,left,right):
    if right < start or end < left:
        return -1
    if left <= start and end <= right:   # ← 여기 수정
        return segment_tree[node]

    mid = (start + end)//2
    bf = query(node*2, start, mid, left, right )
    af = query(node*2+1, mid+1, end, left, right)

    if bf == -1: return af
    elif af == -1: return bf

    min_idx = bf if arr[bf] <=  arr[af] else af
    return min_idx


def divide_conquer(start, end):
    global n
    if start < 0 or end > n-1 or start > end:
        return 0

    min_idx = query(1,0, n-1, start, end)

    cur_area = (end - start + 1) * arr[min_idx]

    af_area = divide_conquer(start, min_idx-1)
    bf_area = divide_conquer(min_idx+1, end)

    return max(cur_area, af_area, bf_area)

def sol(t):
    global segment_tree
    global arr,n
    n, arr = t[0],t[1:]
    segment_tree = [0]*(n*4)
    init(1,0, n-1)
    res = divide_conquer(0,n-1)
    print(res)

while True:
    t = list(map(int, input().split()))
    if len(t) == 1 and t[0] == 0:
        break
    sol(t)
    