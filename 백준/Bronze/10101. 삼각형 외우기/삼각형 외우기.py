a = int(input())
b = int(input())
c = int(input())

s = a+b+c 
if s == 180:
    if a == b == c :
        print("Equilateral")
    elif a != b and b != c and a !=c:
        print("Scalene")
    else:
        print("Isosceles")
else:
    print("Error")