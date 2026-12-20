l = int(input())
a = int(input())
b = int(input())
c = int(input())
d = int(input())

m_day = a//c
a_day = b//d

if a%c != 0 : m_day+=1
if b%d != 0 : a_day+=1

sol = l - max(m_day,a_day)

print(sol)
