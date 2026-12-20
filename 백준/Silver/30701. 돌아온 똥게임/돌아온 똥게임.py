n, d = map(int,input().split())

monster = []
item = []

for i in range(n):
    state, w = map(int,input().split())
    if state == 1:
        monster.append(w)
    else:
        item.append(w)

monster.sort()
item.sort()

m_level = 0
i_level = 0
while m_level < len(monster):
    if d > monster[m_level]:
        d += monster[m_level]
        m_level += 1
    else:
        if i_level < len(item):
            d *= item[i_level]
            i_level+=1
        else:
            break

print(m_level + len(item))
