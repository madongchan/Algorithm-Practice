import sys
input = lambda: sys.stdin.readline().rstrip()
N = int(input())
C = 100
S = 100
for _ in range(N):
    c, s = map(int, input().split())
    if c > s:
        S -= c
    elif c < s:
        C -= s
print(f"{C}\n{S}")
