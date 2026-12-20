def find_down_number(idx,cnt,num):
    if num != "":
        down_number.append(int(num))
    if cnt == 10:
        return
    for i in range(idx,10):
        find_down_number(i+1,cnt+1,str(i)+num)

down_number = []


find_down_number(0, 0, "")

down_number.sort()

max_len = len(down_number)
l = set(down_number)

n = int(input())

try:
    print(down_number[n-1])
except:
    print(-1)
