while True:
    data = input()
    if data == '0':
        break

    while True:
        digi_root = 0
        for i in data:
            digi_root += int(i)
        if digi_root < 10:
            break
        else:
            data = str(digi_root)
    print(digi_root)

