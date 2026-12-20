def find(x):
    if parent[x] == x:
        return x
    temp = find(parent[x])
    parent[x] = temp
    return temp

def union(x):
    x = find(x)
    y = find(x+1)
    parent[x] = y
    
def uperbound(num):
    high = len(l_m)-1
    low = 0
    ans = 0
    while low <= high:
        mid = (low + high) // 2
        if l_m[mid] > num:
            ans = mid
            high = mid - 1
        else:
            low = mid + 1
    return ans

n, m, k = map(int, input().split())

parent = [i for i in range(n+1)]

l_m = list(map(int,input().split()))
k = list(map(int,input().split()))

l_m.sort()

for i in k:
    num_idx = uperbound(i)
    res = find(l_m[num_idx])
    print(res)
    union(res)
