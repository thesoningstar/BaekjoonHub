
N, M = map(int, input().split())

# 1. 비율 계산
ratio = M / N

# 2. 전체 1440분 중 해당 비율만큼 경과된 분 계산
elapsed_minutes = int(ratio * 1440)

# 3. 시간과 분 계산
hours = elapsed_minutes // 60
minutes = elapsed_minutes % 60

# 4. HH:MM 형식으로 출력 (zero-padding 적용)
print(f"{hours:02}:{minutes:02}")