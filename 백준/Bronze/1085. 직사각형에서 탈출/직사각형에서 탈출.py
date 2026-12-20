
x,y,w,h = map(int,input().split())


moved = [x,y,w-x,h-y]

print(min(moved))