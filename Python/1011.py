import sys
input = lambda: sys.stdin.readline().rstrip()
N = int(input())
for _ in range(N):
    X, Y = map(int, input().split())
    # 총 이동거리
    D = Y - X
    # D의 제곱근 (내림)
    M = int(D**0.5)
    
    # Case 1: D가 제곱수일 때 (예: D=16, M=4)
    # 1 2 3 4 3 2 1
    # 정답: 2*M - 1 (7회)
    if D == M * M:
        print(2 * M - 1)
        
    # Case 2: D가 제곱수와 (제곱수+M) 사이일 때 (예: D=17~20, M=4)
    # 1 2 3 4 4 3 2 1
    # 정답: 2*M (8회)
    elif D <= M * M + M:
        print(2 * M)
        
    # Case 3: D가 (제곱수+M)보다 클 때 (예: D=21~24, M=4)
    # (이때는 M=4가 아니라 M=5 기준으로 Case 2에 가까워짐)
    # 1 2 3 4 5 4 3 2 1
    # 정답: 2*M + 1 (9회)
    else: # (D > M * M + M)
        print(2 * M + 1)