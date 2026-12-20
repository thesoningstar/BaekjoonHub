import math

def ccw(a, b, c):
    """
    세 점 (a, b, c)에 대해 CCW 판별
    :return: >0 (반시계), <0 (시계), 0 (일직선)
    """
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def distance_squared(p1, p2):
    """
    두 점 사이의 거리 제곱
    """
    return (p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2


def convex_hull(points):
    """
    볼록 껍질을 구하는 Graham's Scan 알고리즘
    """
    # 기준점(가장 아래, 왼쪽 점)
    lowest_point = min(points, key=lambda p: (p[1], p[0]))

    # 기준점 기준으로 반시계 방향 정렬, 거리로 2차 정렬
    points.sort(
        key=lambda p: (math.atan2(p[1] - lowest_point[1], p[0] - lowest_point[0]), distance_squared(lowest_point, p)))

    hull = [lowest_point]
    for point in points:
        while len(hull) > 1 and ccw(hull[-2], hull[-1], point) <= 0:
            hull.pop()
        hull.append(point)
    return hull


# 입력 처리
n = int(input())
l = [tuple(map(int, input().split())) for _ in range(n)]

res_l = convex_hull(l)
print(len(res_l))
