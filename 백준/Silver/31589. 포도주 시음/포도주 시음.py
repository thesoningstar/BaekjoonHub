def wine_total(l,k):
    l.sort()
    total = l[-1]

    for i in range((k-1)//2):
        right, left = -2-i, i
        temp = l[right] - l[left]
        total += temp

    return total

n, k = map(int,input().split())
l = list(map(int, input().split()))
res = wine_total(l,k)

print(res)