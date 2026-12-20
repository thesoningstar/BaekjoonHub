n = int(input())
l = list(input())
cnt = 0
temp = ""
for i in range(len(l)-1,-1,-1):

    if len(temp) == 3:
        temp = l[i]
        cnt += 1
    elif len(temp) == 2 and l[i] == "0":
        if temp[0] == "0":
            temp = "00"
        else:
            temp = "0"
        cnt+=1
    elif int(l[i] + temp) >= 642:
        if temp[0] == "0":
            temp = "0"
        else:
            temp = ""
        temp = l[i] + temp
        cnt += 1
    else:
        temp = l[i] + temp
#     print(temp)
# print(temp)
if temp != "":
    if int(temp) >= 642:
        cnt += 2
    else:
        cnt += 1
print(cnt)