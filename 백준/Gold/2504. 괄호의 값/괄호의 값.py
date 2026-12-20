
def value_vps(s):
    stack1 = []
    stack2 = []
    ans = []
    for i in range(len(s)):
        if s[i] == "(":
            stack1.append("(")
        elif s[i] == ")":
            if not stack1:
                return 0
            else:
                stack1.pop()
                if s[i-1] == "(":
                   ans.append(2 * 2**len(stack1) * 3**len(stack2))
        elif s[i] == "[":
            stack2.append("[")
        else:
            if not stack2:
                return 0
            else:
                stack2.pop()
                if s[i-1] == "[":
                    ans.append(3 * 2**len(stack1) * 3**len(stack2))

    if stack1 or stack2:
        return 0
    else:
        return sum(ans)


s = input()

res = value_vps(s)

print(res)

