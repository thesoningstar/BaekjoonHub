def change(x):
    if x == 1:
        return 0
    else:
        return 1

def man_change(idx):
    global n
    for i in range(idx,n+1,idx):
        l[i] = change(l[i])
def woman_change(idx):
    global n
    l[idx] = change(l[idx])
    for i in range(1,n//2):
        left, right = idx - i, idx + i
        if left == 0 or right == n+1:
            return
        elif l[left] != l[right]:
            return
        else:
            l[left] = change(l[left])
            l[right] = change(l[right])


n = int(input())
l = [" "] + list(map(int,input().split()))


k = int(input())
for i in range(k):
    state, idx = map(int,input().split())
    if state == 1:
        man_change(idx)
    else:
        woman_change(idx)
l.pop(0)

for i in range(n):
    if i%20 == 0 and i != 0:
        print()
    print(l[i],end = " ")
