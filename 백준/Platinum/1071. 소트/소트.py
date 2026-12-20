def last_change():
    k = l[-1]
    temp = []
    i = 0

    while l[n-1-i] == k :
        temp.append(l.pop())
        i+=1

    idx = len(l)-1

    while l[len(l)-1] == l[idx]:
        idx-=1
        if idx == -1:
            break
    
    idx += 1

    for i in range(len(temp)):
        l.insert(idx,k)




def find_idx(idx, k):
    for i in range(idx,n):
        if k < l[i]:
            return i
    return 999

n = int(input())
l = list(map(int,input().split()))


l.sort()

for i in range(n-1):
    if l[i]+1 == l[i+1]:
        idx = find_idx(i+1,l[i]+1)
        if idx == 999:
            last_change()
            continue
        temp = l.pop(idx)
        l.insert(i+1,temp)

print(*l)

