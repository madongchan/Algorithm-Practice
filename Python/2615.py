# 전략: 바둑판을 돌면서 각 칸에 돌이 놓여있는 경우, 그 돌을 시작점으로 해서 5알이 연속되어 있는지 확인하기
# 출력에서 가장 처음 만난 5알 연속인 위치를 찾으라고 했으니까, 오른쪽, 아래쪽, 오른쪽 아래 대각선 \, 오른쪽 위 대각선 / 이렇게 4가지 경우를 찾으라는 소리같음
import sys
N = 19
board = []

for _ in range(N):
    line = list(map(int, sys.stdin.readline().split()))
    board.append(line) # 열 추가

directions = [
    #(dy, dx) 행 변화량, 열 변화량
    # 오른쪽
    (0, 1),
    # 아래쪽
    (1, 0),
    # 오른쪽 아래 대각선
    (1, 1),
    # 오른쪽 위 대각선
    (-1, 1)
]

for r in range(N):
    for c in range(N):
        color = board[r][c]
        # 빈칸이면 건너뛰기
        if color == 0:
            continue

        # 찾았으면 오목 검사하기
        # 오른쪽부터 차례대로 방향 진행
        for dy, dx in directions:
            # 5개인지 카운트
            count = 1
            # 현재 돌 포함 1개로 시작
            for i in range(1, 5):
                # 이동 후 좌표 계산
                nr, nc = r + i*dy, c + i*dx

                # 바둑판 밖으로 나갔는지 계산 and 같은 색의 바둑알이 두어져 있는지도 확인
                if 0 <= nr < 19 and 0 <= nc < 19 and board[nr][nc] == color:
                    count += 1
                else:
                    break
            
            # 5알이라면, 색깔과 위치 출력
            if count == 5:
                # 틀려서 추가로 생각해야 하는 점 시사
                # 6알이 나란히 있을 때, 첫번째 돌에서 검사하면 틀린다. 하지만, 두번째 돌에서 시작하면 5알로 검사 로직이 돌기 때문에 맞다. 그래서, 이러한 문제를 해결하기 위해 시작점 이전 칸 검사도 필요하다
                pr, pc = r - dy, c - dx # 이전 칸 좌표
                #경계값 검사 and 이전 칸의 색깔이 같아면 6알 이상이 됨
                if 0 <= pr < N and 0 <= pc < N and board[pr][pc] == color:
                    continue
                # 5번째 돌 다음 칸(6번째 돌)을 검사해야 함.
                nr_next, nc_next = r + 5 * dy, c + 5 * dx # 6번째 돌 좌표
                # 경계 안에 있고, 6번째 칸의 색깔이 같다면 장목!
                if 0 <= nr_next < N and 0 <= nc_next < N and board[nr_next][nc_next] == color:
                    continue


                print(color)
                print(r + 1, c + 1)
                return

# 승부가 결정되지 않았기 때문에 0을 출력
print(0)