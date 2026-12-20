s = input()

r = "KOREA"
idx = 0 

for i in s:
    if r[idx%5] == i:
        idx += 1
        
print(idx)