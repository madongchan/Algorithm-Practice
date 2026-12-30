import sys



N = int(sys.stdin.readline())

S_coords = list(map(int, sys.stdin.readline().split()))



# 정렬을 한다

S_coords.sort()



# 투 포인터로 left와 rigth 인덱스들의 값을 비교해서 0이 아니면, 더해서 출력한다.

left = 0

right = N - 1



while left < right:

current_sum = S_coords[left] + S_coords[right]

# 짝 지어진다면 left와 right를 한칸씩 땡겨오기

if current_sum == 0:

left += 1

right -= 1

else:

# 짝이 안 지어진다면 합을 구해서 출력

print(S_coords[left] + S_coords[right])