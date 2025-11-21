from collections import defaultdict, deque

number_locations = defaultdict(tuple)
for r in range(5): # 행 (0~4)
    line = list(map(int, input().split()))
    for c in range(5): # 열 (0~4)
        number_locations[line[c]] = (r, c)

# 불렀는지 확인
check_board = [[False] * 5 for _ in range(5)]

row_sum = [0] * 5    # 각 행(0~4)에 체크된 칸의 개수
col_sum = [0] * 5    # 각 열(0~4)에 체크된 칸의 개수
diag_sum = [0] * 2   # [0]: 왼쪽 위 -> 오른쪽 아래 대각선, [1]: 오른쪽 위 -> 왼쪽 아래 대각선

# 사회자가 부른 번호들을 리스트에 넣기
call_num = deque()
for _ in range(5):
    line_numbers = list(map(int, input().split()))
    call_num.extend(line_numbers)

bingo_count = 0
# 부른 숫자를 하나씩 꺼내서 불렀는지 확인
for i in range(1, 26):
    # 숫자 꺼내기
    called_number = call_num.popleft()
    # 위치 찾기
    r, c = number_locations[called_number]
    # 체크 로직
    # 만약 중복되었다면
    if check_board[r][c] == True:
        continue
    # 만약 체크되지 않았다면 체크 해주기
    if check_board[r][c] == False:
        check_board[r][c] = True
    
    # 행 합계 및 빙고 확인
    row_sum[r] += 1
    if row_sum[r] == 5:
        bingo_count += 1
    
    # 열 합계 및 빙고 확인
    col_sum[c] += 1
    if col_sum[c] == 5:
        bingo_count += 1

    # \ 대각선 빙고 확인
    if r == c:
        diag_sum[0] += 1
        if diag_sum[0] == 5:
            bingo_count += 1
    
    # / 대각선 빙고 확인
    if r + c == 4:
        diag_sum[1] += 1
        if diag_sum[1] == 5:
            bingo_count += 1

    # 종료 조건 확인
    if bingo_count >= 3:
        print(i)
        break