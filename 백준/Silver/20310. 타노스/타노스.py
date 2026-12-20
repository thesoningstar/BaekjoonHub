s = list(input())

zero_cnt = s.count("0") // 2
one_cnt = s.count("1") // 2


#1은 앞에서 부터 0은 뒤에서 부터??
#00011110011

res = []

for i in s:
    if i == "0" and zero_cnt != 0:
        res.append(i)
        zero_cnt -= 1

    if i == "1" and one_cnt == 0:
        res.append(i)
    elif i == "1" and one_cnt != 0:
        one_cnt -= 1

print("".join(res))


