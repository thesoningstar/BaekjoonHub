w, h = map(int,input().split())
p, q = map(int,input().split())
t = int(input())

move_x =  t % (w*2)
move_y =  t % (h*2)

p += move_x
q += move_y

if p > w:
    p = abs(w - (p-w))
    
if q > h:
    q = abs(h - (q-h))
    
print(p,q)