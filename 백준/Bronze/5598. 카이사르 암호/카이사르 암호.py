word = input()

result = ""
for c in word:
    bf_c = ord(c) - 3
    if bf_c < 65:
        bf_c += 26
    result += chr(bf_c)

print(result)

