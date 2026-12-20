n = int(input())
l = list(map(int,input().split()))

prefix_sum = 0
result = 0
for i in l:
    result += prefix_sum*i
    prefix_sum += i

print(result)


