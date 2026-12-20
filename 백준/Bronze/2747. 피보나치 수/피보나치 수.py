n = int(input())
    
    
fi = [0,1,1]

if n < 3:
    print(fi[n])
else:
    for i in range(n-2):
        fi.append(fi[-1]+fi[-2])
    print(fi[n])