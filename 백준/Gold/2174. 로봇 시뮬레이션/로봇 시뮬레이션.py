class Board:
    def __init__(self, width, height, robot_count):
        self.width = width
        self.height = height
        self.robot_count = robot_count
        self.robots = []  # 인스턴스 속성

    def add_robot(self, robot):
        self.robots.append(robot)

    def check_wall(self, robot_index):
        robot_x = self.robots[robot_index].x
        robot_y = self.robots[robot_index].y
        if robot_x < 1 or robot_x > self.width or robot_y < 1 or robot_y > self.height:
            print(f"Robot {robot_index + 1} crashes into the wall")
            return True
        return False

    def check_collision(self, robot_index):
        robot_x = self.robots[robot_index].x
        robot_y = self.robots[robot_index].y
        for i in range(self.robot_count):
            if i == robot_index:
                continue
            if [self.robots[i].x,self.robots[i].y ] == [robot_x, robot_y]:
                print(f"Robot {robot_index + 1} crashes into robot {i + 1}")
                return True
        return False

class Robot:
    DIRECTION_MAP = {"E": 0, "S": 1, "W": 2, "N": 3}
    DX = [1, 0, -1, 0]
    DY = [0, -1, 0, 1]

    def __init__(self, x, y, direction):
        self.x = x
        self.y = y
        self.direction = self.DIRECTION_MAP[direction]

    def rotate_left(self):
        self.direction = (self.direction - 1) % 4

    def rotate_right(self):
        self.direction = (self.direction + 1) % 4

    def move_forward(self):
        self.x += self.DX[self.direction]
        self.y += self.DY[self.direction]

# 입력 처리 및 실행
width, height = map(int, input().split())
num_robots, num_commands = map(int, input().split())

board = Board(width, height, num_robots)

for _ in range(num_robots):
    x, y, direction = input().split()
    robot = Robot(int(x), int(y), direction)
    board.add_robot(robot)

for _ in range(num_commands):
    robot_index, command, count = input().split()
    robot_index = int(robot_index) - 1
    count = int(count)

    if command == "L":
        for _ in range(count):
            board.robots[robot_index].rotate_left()
    elif command == "R":
        for _ in range(count):
            board.robots[robot_index].rotate_right()
    elif command == "F":
        for _ in range(count):
            board.robots[robot_index].move_forward()
            if board.check_wall(robot_index):
                exit()
            if board.check_collision(robot_index):
                exit()

print("OK")
