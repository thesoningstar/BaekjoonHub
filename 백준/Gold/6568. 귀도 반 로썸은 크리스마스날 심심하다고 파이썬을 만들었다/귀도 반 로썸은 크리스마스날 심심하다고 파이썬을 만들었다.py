while True:
    ex_lst = []
    try:
        for i in range(32):
            ex = int(input(), 2)
            ex_lst.append(ex)
    except:
        break  # EOF면 프로그램 종료

    pc = 0
    acc = 0
    while True:
        pc %= 32
        ex = ex_lst[pc]
        pc += 1
        opcode, operand = ex//32, ex%32
        if opcode == 0:
            ex_lst[operand] = acc
        elif opcode == 1:
            acc = ex_lst[operand]
        elif opcode == 2:
            if acc == 0:
                pc = operand
        elif opcode == 3:
            pass
        elif opcode == 4:
            acc -= 1
            acc %= 256
        elif opcode == 5:
            acc += 1
            acc %= 256
        elif opcode == 6:
            pc = operand
        elif opcode == 7:
            break

    print(f"{acc:08b}")

