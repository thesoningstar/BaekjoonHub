n = int(input())
sp = " "
st = "*"
for i in range(n):
    print((n*2-i-1)*sp + st, end="")
    print(sp*n + st + sp + sp*i*2 + st + sp*(n-1-i))

for i in range(n-1, -1, -1):
    print(i*sp + st + sp*(n*2-i*2-1), end="")
    print(sp*n + st + sp + sp*i*2 + st + sp*(n-1-i))