s1,s2,s3 = map(int,input().split())

lst = [0]*(s1+s3+s3+1)

for i in range(1, s1+1):
    for j in range(1, s2+1):
        for k in range(1, s3+1):
            t = i + j + k
            lst[t] += 1
max_frequency = max(lst)
index = lst.index(max_frequency)
print(index)