t = int(input())

for _ in range(t):
    str_num = input()
    re_str_num = str_num[::-1]
    new_num = int(str_num) + int(re_str_num)
    new_num = str(new_num)
    if new_num == new_num[::-1]:
        print("YES")
    else:
        print("NO")