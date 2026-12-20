n = int(input())

lst = [1,2]*(n//2)

if n % 2 == 1:
    lst.append(3)

print(*lst)