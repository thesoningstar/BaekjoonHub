
n3 = "979759"
n2 = "2937"

n = int(input())
res = ""

if n == 1:
    print(-1)
else:
    if n % 2 == 1:
        res = n3 + n2*(n//2 - 1)
    else:
        res = n2*(n//2)
    print(res)