t = int(input())


dxy = [(0, 1), (1, 0), (0, -1), (-1, 0)]


for _ in range(t):
    command = input()
    x_l = [0]
    y_l = [0]

    turtle_x, turtle_y = 0, 0
    turtle_d = 0

    for cmd in command:
        if cmd == "F":
            turtle_x += dxy[turtle_d][0]
            turtle_y += dxy[turtle_d][1]
        elif cmd == "B":
            turtle_x -= dxy[turtle_d][0]
            turtle_y -= dxy[turtle_d][1]
        elif cmd == "R":
            turtle_d = (turtle_d + 1) % 4
        elif cmd == "L":
            turtle_d = (turtle_d - 1) % 4

        x_l.append(turtle_x)
        y_l.append(turtle_y)

    x_min, x_max = min(x_l), max(x_l)
    y_min, y_max = min(y_l), max(y_l)
    area = abs(x_max - x_min) * abs(y_max - y_min)

    print(area)

