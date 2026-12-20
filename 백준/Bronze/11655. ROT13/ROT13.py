word = input()

result = ""

for c in word:
    if 65 <= ord(c) < 65+26:
        ascii = ord(c) + 13
        if ascii >= 65+26:
            ascii -= 26
        result += chr(ascii)
    elif 97 <= ord(c) < 97+26:
        ascii = ord(c) + 13
        if ascii >= 97+26:
            ascii -= 26
        result += chr(ascii)
    else:
        result += c
print(result)