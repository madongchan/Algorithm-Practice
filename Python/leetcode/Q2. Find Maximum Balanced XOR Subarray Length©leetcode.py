from typing import List


class Solution:
    def maxBalancedSubarray(self, nums: List[int]) -> int:
        # 1 <= nums.length <= 10^5라서 과거의 상태를 기억하는 해시맵으로 풀어야함
        # 과거의 누적 xor값이랑 현재 누적 xor 값이 같으면 그 사이 구간은 0이다.
        # Key: (누적 XOR, 누적 홀짝 밸런스)
        # Value: 이 상태가 처음 나타난 인덱스
        # 초기화: 아무것도 안 했을 때(인덱스 -1)는 XOR 0, 밸런스 0
        state_map = { (0, 0): -1 }

        cur_xor = 0 # 누적 XOR 값
        cur_bal = 0 # 누적 홀짝 밸런스
        max_len = 0 # 최대 균형 잡힌 부분 배열 길이

        for i, num in enumerate(nums):
            cur_xor ^= num

            if (num & 1) == 1: # 홀수면
                cur_bal += 1
            else:
                cur_bal -= 1

            cur_state = (cur_xor, cur_bal)

            # 과거 기록 조회
            if cur_state in state_map:
                prev_index = state_map[cur_state]
                max_len = max(max_len, i - prev_index)
            else:
                state_map[cur_state] = i
        return max_len
