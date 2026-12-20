br,bc = map(int, input().split())
dr,dc = map(int, input().split())
jr,jc = map(int, input().split())


bessie_move = abs(br-jr) + abs(bc-jc) - min(abs(br-jr) , abs(bc-jc))
daisy_move = abs(dr-jr) + abs(dc-jc)


if bessie_move > daisy_move:
    print("daisy")
elif bessie_move < daisy_move:
    print("bessie")
else:
    print("tie")