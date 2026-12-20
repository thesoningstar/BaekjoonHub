import sys 
input = sys.stdin.readline
def range_sum_qurey(tree,node,start,end, L, R):
    if R < start or end  < L:
        return 0
    if L<= start and end <= R:
        return tree[node]

    mid = (start+end)//2
    left_child = node*2 + 1
    right_child = node*2 + 2
    total = range_sum_qurey(tree,left_child,start,mid,L,R) + range_sum_qurey(tree,right_child,mid+1,end,L,R)
    
    return total

def update_segment_tree(tree, node,start,end,target):
    if start > target or  end < target:
        return
    if start != end:
        mid = (start+end)//2
        left_child = node*2 + 1
        right_child = node*2 + 2
        update_segment_tree(tree,left_child,start,mid,target)
        update_segment_tree(tree,right_child,mid+1,end,target)
        
    tree[node]+=1



t = int(input())
for _ in range(t):
    cnt = 0
    n,m,k = map(int,input().split())
    l = []
    for i in range(k):
        l.append(list(map(int,input().split())))
    l.sort()
    tree = [0]*(1001*4)
    for n,m in l:
        cnt += range_sum_qurey(tree,0,0,1000,m+1,1000)
        update_segment_tree(tree,0,0,1000,m)
    print("Test case %d: %d"%(_+1 ,cnt))