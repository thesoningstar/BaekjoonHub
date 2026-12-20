n,k,c = map(int, input().split())
lst = list(map(int, input().split()))

lst.sort()
bag = 0
point = 0

window = sum(lst[:k])

for x in range(1,c+1):
    if k + point < n and bag + lst[point] <= x:
        bag += lst[point]
        window -= lst[point]
        window += lst[k+point]
        point += 1
    print(window)