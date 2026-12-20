import sys
sys.setrecursionlimit(10**5)
def build_segment_tree(arr):
    n = len(arr)
    tree = [0]*(4 * n)
    def build(node,start,end):
        if start == end:
            tree[node] = arr[start]
        else:
            mid = (start + end)//2

            left_child = 2*node + 1
            right_child = 2*node + 2

            left = build(left_child,start,mid)
            right = build(right_child,mid+1,end)
            tree[node] = max(left, right)

        return tree[node]
    build(0,0,n-1)

    return tree


def range_max_query(tree,node,start,end,L,R):
    if R < start or L > end:
        return -1
    if L<=start and end<=R:
        return tree[node]

    mid = (start + end)//2
    left_child = 2*node + 1
    right_child = 2*node + 2

    left_max = range_max_query(tree,left_child,start,mid,L,R)
    right_max = range_max_query(tree,right_child,mid+1,end,L,R)

    return max(left_max, right_max)


n, m = map(int,input().split())

l = list(map(int,input().split()))
tree = build_segment_tree(l)

# print(tree)
ans = []
for i in range(m-1,n-(m-1)):
    left = i-(m-1)
    right = i+(m-1)
    rmq = range_max_query(tree,0,0,n-1,left,right)
    ans.append(rmq)

print(*ans)