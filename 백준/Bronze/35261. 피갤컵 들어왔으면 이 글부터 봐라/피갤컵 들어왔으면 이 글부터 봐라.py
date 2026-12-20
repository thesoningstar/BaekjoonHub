n = int(input())
input_word = input()
check_word = "eagle"
ans = []
for i in range(n-4):
    cnt = 0
    for j in range(i,i+5):
        if check_word[j-i] != input_word[j]:
            cnt += 1
    ans.append(cnt)

res = min(ans)
# print(ans)
print(res)

