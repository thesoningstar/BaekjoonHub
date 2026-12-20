
def check_prime(n):
    if n == 1:
        return False
    if n == 2:
        return True
    for i in range(2, int(n**0.5)+2):
        if n % i == 0:
            return False
    return True

def dfs(n,cnt,target):
    if not check_prime(n):
        return
    if cnt == target:
        print(n)
        return
    for i in r:
        dfs(n*10+i,cnt+1,target)

r = [1,3,5,7,9]


n = int(input())

dfs(2,1,n)
dfs(3,1,n)
dfs(5,1,n)
dfs(7,1,n)