n = int(input())
l= list(map(int,input().split()))

cnt = 0

# 홀짝이 번갈아 나온 수 or 짝홀


result = []
result.append(l[0])

for i in l[1:]:
    if result[-1]%2 != i%2:
        result.append(i)

print(len(result))