t = int(input())


for _ in range(t):
    name_lst = input().split()
    name_lst[0] = "god"

    new_name = "".join(name_lst)
    print(new_name)