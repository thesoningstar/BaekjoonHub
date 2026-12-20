import sys
input = sys.stdin.readline
def sol(b, n):
    #abs() : 절댓값, 차이를 구할 때 자주 씀
    #**  : 제곱
    small = 9876543210
    ans = 0
    for i in range(1,b+1):
        if small > abs(b - i**n):
            ans = i
            small = abs(b-i**n)
        if i**n > b:
            break

    print(ans)
    return


while True:
    b,n = map(int,input().split())
    if b == 0 and n == 0:
        break
    sol(b,n)