nums = input().split()
nums = list(map(int, nums))
#발생 여부를 확인하는 변수
flag = False
max_nums = [100,100,200,200,300,300,400,400,500]
total = 0
#해커 판단 + 합 구하기
for i in range(len(nums)):
    if max_nums[i] < nums[i]:
        flag = True
for i in range(len(nums)):
    total += nums[i]

#해커인지 확인 -> total 점수 확인
if flag == True:
    print("hacker")
elif total < 100:
    print("none")
else:
    print("draw")