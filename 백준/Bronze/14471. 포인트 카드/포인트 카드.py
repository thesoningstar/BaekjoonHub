n, m = map(int, input().split())
p_cards = [list(map(int, input().split())) for i in range(m)]
p_cards.sort(reverse=True)

total = 0

for i in range(m-1):
    add_p = n - p_cards[i][0]
    if add_p > 0:
        total += add_p

print(total)
