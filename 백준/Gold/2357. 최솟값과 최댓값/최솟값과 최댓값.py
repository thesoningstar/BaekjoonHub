import sys
sys.setrecursionlimit(10**5)


def min_init(start,end,node):
    if start == end:
        min_segment_tree[node] = arr[start]
        return min_segment_tree[node]
    mid = (start + end)//2
    left = min_init(start,mid,node*2)
    right =min_init(mid+1,end,node*2+1)
    min_segment_tree[node] = left if left<right else right
    return min_segment_tree[node]

def max_init(start,end,node):
    if start == end:
        max_segment_tree[node] = arr[start]
        return max_segment_tree[node]
    mid = (start + end)//2
    left = max_init(start,mid,node*2)
    right =max_init(mid+1,end,node*2+1)
    max_segment_tree[node] = left if left>right else right
    return max_segment_tree[node]


def Find_min_RMQ(start,end,left,right,node):
    if start > right or end < left:
        return 1000000001
    if start >= left and end <= right:
        return min_segment_tree[node]
    mid = (start+end)//2
    l = Find_min_RMQ(start,mid,left,right,node*2)
    r = Find_min_RMQ(mid+1,end,left,right,node*2+1)
    m = r if r < l else l
    return m
def Find_max_RMQ(start,end,left,right,node):
    if start > right or end < left:
        return 0
    if start >= left and end <= right:
        return max_segment_tree[node]
    mid = (start+end)//2
    l = Find_max_RMQ(start,mid,left,right,node*2)
    r = Find_max_RMQ(mid+1,end,left,right,node*2+1)
    m = r if r > l else l
    return m
arr = [0]
n , m = map(int, sys.stdin.readline().split())

min_segment_tree = [0]*(n*5)
max_segment_tree = [0]*(n*5)

for i in range(n):
    arr.append(int(sys.stdin.readline()))

min_init(1,n,1)
max_init(1,n,1)

for _ in range(m):
    a,b = map(int,sys.stdin.readline().split())
    print(Find_min_RMQ(1,n,a,b,1),end = " ")
    print(Find_max_RMQ(1,n,a,b,1))