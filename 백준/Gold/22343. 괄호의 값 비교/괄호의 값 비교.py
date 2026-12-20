def bracket_expression(s):
    stack = []
    p_cnt = 0
    for i in range(len(s)):
        if s[i] == "(":
            p_cnt += 1
        else:
            if s[i-1] == "(":
                p_cnt -= 1
                stack.append(p_cnt)
            else:
                p_cnt -= 1
    n_squared = [0]*3000001
    for sq in stack:
        n_squared[sq] += 1
    for i in range(3000000):
        if n_squared[i] > 1:
            n_squared[i+1] += n_squared[i]//2
            n_squared[i] = n_squared[i]%2
    return n_squared


def sol():
    a = input()
    b = input()
    a_squared = bracket_expression(a)
    b_squaerd = bracket_expression(b)
    for i in range(3000000,-1,-1):
        if a_squared[i] > b_squaerd[i]:
            return ">"
        elif a_squared[i] < b_squaerd[i]:
            return "<"
    return "="




t = int(input())

for _ in range(t):
    res = sol()
    print(res)