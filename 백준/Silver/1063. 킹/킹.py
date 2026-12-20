
def is_out_of_bounds(r, c):
    if r < 0 or c < 0 or r > 8-1  or c > 8-1:
        return True
    else:
        return False


drc = {"R":(0,1), "L":(0,-1) , "B":(-1,0), "T":(1,0), "RT":(1,1), "LT":(1,-1), "RB": (-1,1), "LB":(-1,-1)}


king_location,stone_location ,n = input().split()

n = int(n)
king_c = ord(king_location[0]) - ord('A')
king_r = int(king_location[1]) - 1

stone_c = ord(stone_location[0]) - ord('A')
stone_r = int(stone_location[1]) - 1


for i in range(n):
    command = input()
    dr, dc = drc[command]

    if is_out_of_bounds(king_r + dr, king_c + dc):
        continue

    if [king_r+dr, king_c+dc] == [stone_r, stone_c]:
        if is_out_of_bounds(stone_r + dr , stone_c + dc):
            continue
        stone_r += dr
        stone_c += dc

    king_r += dr
    king_c += dc

print(f"{chr(king_c+65)}{king_r+1}")
print(f"{chr(stone_c+65)}{stone_r+1}")
