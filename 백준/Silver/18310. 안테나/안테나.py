n = int(input())
lst = list(map(int,input().split()))

lst.sort()

idx = lst[(n-1)//2]

print(idx)