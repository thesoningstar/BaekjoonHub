import sys
from functools import cmp_to_key
input = sys.stdin.readline

ROT = {'0': '0', '1': '1', '2': '2', '5': '5', '6': '9', '8': '8', '9': '6'}

def rot(s):
    # 180도 회전 = 뒤집기 + 6↔9 바꾸기
    return "".join([ROT[c] for c in s[::-1]])

def compare(a, b):
    if a + b > b + a:
        return -1
    if a + b < b + a:
        return 1
    return 0

n = int(input())
in_lst = input().split()
lst = []
for s in in_lst:
    lst.append(rot(s))

max_s = lst[0]
for c in lst:
    if len(max_s) < len(c):max_s = c
    elif len(max_s) == len(c): max_s = max(max_s,c)
lst.append(max_s)
lst.sort(key = cmp_to_key(compare))

res = "".join(lst)
print(rot(res))