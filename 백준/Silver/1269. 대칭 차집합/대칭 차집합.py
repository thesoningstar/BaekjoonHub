n, m = map(int,input().split())

a = set(map(int, input().split()))
b = set(map(int, input().split()))

k = (a-b)|(b-a)

result = len(k)

print(result)


