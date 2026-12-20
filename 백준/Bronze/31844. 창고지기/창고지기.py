l = input()

# 로봇
r = l.find("@")
# 이동
k = l.find("!")
#박스
b = l.find("#")


if r< b < k or r > b > k:
    result = abs(r-k) - 1
else:
    result = -1

print(result)