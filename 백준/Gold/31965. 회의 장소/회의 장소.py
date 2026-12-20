def lower_b(k):
    low = 0
    high = len(x_lst)-1

    ans = -1
    while low <= high:
        mid = (high + low)//2

        if x_lst[mid] <= k:
            ans = mid
            low = mid + 1
        else:
            high = mid -1
    return ans
def upper_b(k):
    low = 0
    high = len(x_lst) - 1
    ans = -1
    while low <= high:
        mid = (high + low) // 2
        if x_lst[mid] >= k:
            ans = mid
            high = mid - 1
        else:
            low = mid + 1
    return ans
import sys 
input = sys.stdin.readline
n,q = map(int,input().split())

x_lst =  list(map(int, input().split()))

d_lst = []
for i in range(n-1):
    distance = x_lst[i+1] - x_lst[i]
    d_lst.append(distance)

left_prefix = [0]
cnt = 1
temp = 0
for d in d_lst:
    temp = left_prefix[-1] + d*cnt
    left_prefix.append(temp)
    cnt += 1

right_prefix = [0]

cnt = 1
temp = 0
for d in d_lst[::-1]:
    temp = right_prefix[-1] + d*cnt
    right_prefix.append(temp)
    cnt += 1
right_prefix.reverse()

for _ in range(q):
    left, right = map(int,input().split())
    left_idx = upper_b(left)
    right_idx = lower_b(right)

    if left_idx == -1 or right_idx == -1:
        print(0)
    elif abs(left_idx - right_idx) <= 1:
        print(0)
    else:


        mid_idx = (left_idx+right_idx)//2
        mid_value = right_prefix[mid_idx] - right_prefix[right_idx] - abs(x_lst[mid_idx] - x_lst[right_idx]) * (n - right_idx-1)
        mid_value += left_prefix[mid_idx] - left_prefix[left_idx] - abs(x_lst[mid_idx] - x_lst[left_idx]) * left_idx
        r_value = left_prefix[right_idx] - left_prefix[left_idx] - abs(x_lst[right_idx] - x_lst[left_idx]) * left_idx
        l_value = right_prefix[left_idx] - right_prefix[right_idx] -  abs(x_lst[right_idx] - x_lst[left_idx]) *  (n - right_idx-1)

        res = abs(max(r_value,l_value) - mid_value)
        print(res)