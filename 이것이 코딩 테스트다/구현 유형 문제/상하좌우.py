import sys

n = int(input())

x, y = 1, 1

# 방향 문자열 스플릿
plans = input().split()

# L, R, U, D에 따른 이동 방향
# 행(세로)
dx = [0, 0, -1, 1]
# 열(가로)
dy = [-1, 1, 0, 0]
# 이동 타입 정의
move_types = ['L', 'R', 'U', 'D']

# 이동 계획을 하나씩 확인
for plan in plans:
    # 이동 타입에 맞는 방향으로 이동 했을 때의 예상 위치 확인
    nx, ny = 0, 0
    for i in range(len(move_types)):
        if plan == move_types[i]:
            nx = x + dx[i]
            ny = y + dy[i]
        
        # 예측 위치가 공간을 벗어나는 경우 무시
        if nx < 1 or ny < 1 or nx > n or ny > n:
            continue
        # 이동 수행
        x, y = nx, ny

print(x, y)