# LeetCode 풀이 (Python)

`Solution` 클래스만 있어 사이트에 붙여 넣어 실행합니다.

## 대표 풀이

### Minimum Time to Complete All Deliveries

- **문제:** 드론 두 대가 각각 d1개, d2개의 배달을 수행하며 배달 하나에는 1시간이 걸립니다. 드론 i는 r_i의 배수 시각에 충전으로 쉬며, 같은 시각에는 한 대만 배달할 수 있습니다. 모든 배달이 끝나는 가장 이른 시각을 구합니다. ([원문](https://leetcode.com/problems/minimum-time-to-complete-all-deliveries/))
- **단순한 방법:** 시각을 하나씩 늘리며 완료 가능 여부를 따지면 연산이 너무 많습니다. 배달 수가 최대 10^9이므로 차례로 확인해서는 해결할 수 없습니다.
- **풀이:** 시각 T 안에 완료할 수 있으면 더 긴 시각도 항상 가능하므로 답을 이분 탐색합니다. 각 드론의 가용 시간 조건인 T - T/r1 >= d1과 T - T/r2 >= d2를 확인합니다. 둘 다 쉬는 최소공배수 배수 시각을 뺀 T - T/lcm >= d1 + d2 조건까지 모두 통과하는 최소 T를 찾습니다.
- **시간 복잡도:** 선형 탐색 대신 O(log(d1 + d2))
- **코드:** [Minimum Time to Complete All Deliveries.py](Minimum%20Time%20to%20Complete%20All%20Deliveries.py)

### Find Maximum Balanced XOR Subarray Length

- **문제:** 최대 길이 10^5인 배열이 주어집니다. 구간 원소의 XOR이 0이고 짝수와 홀수의 개수가 같은 가장 긴 연속 구간의 길이를 구합니다. ([원문](https://leetcode.com/problems/find-maximum-balanced-xor-subarray-length/))
- **단순한 방법:** 모든 연속 구간의 XOR과 홀짝 개수를 직접 세면 O(N^2)이 됩니다. 배열 크기가 커서 모든 쌍을 비교할 수 없습니다.
- **풀이:** 누적 XOR과 홀수 수에서 짝수 수를 뺀 값을 하나의 상태로 묶습니다. 이 상태가 같은 두 지점 사이는 XOR이 0이고 홀수와 짝수 개수가 같습니다. 각 상태가 처음 나온 위치만 해시맵에 저장하고 같은 상태를 다시 만날 때 거리를 계산해 최댓값을 갱신합니다.
- **시간 복잡도:** O(N^2) 대신 O(N)
- **코드:** [Q2. Find Maximum Balanced XOR Subarray Length©leetcode.py](Q2.%20Find%20Maximum%20Balanced%20XOR%20Subarray%20Length%C2%A9leetcode.py)

## 전체 문제

| 문제 | 요약 | 푼 방법 | 풀이 파일 |
| --- | --- | --- | --- |
| [Find Missing Elements](https://leetcode.com/problems/find-missing-elements/) | 배열 최솟값과 최댓값 사이에서 빠진 정수 목록 찾기 | 최소·최대 선형 탐색 | [Find Missing Elements.py](Find%20Missing%20Elements.py) |
| [Lexicographically Smallest Palindromic Permutation Greater Than Target](https://leetcode.com/problems/lexicographically-smallest-palindromic-permutation-greater-than-target/) | 글자를 재배열해 목표 문자열보다 큰 팰린드롬 중 가장 작은 것 만들기 | Counter, 백트래킹 | [Lexicographically Smallest Palindromic Permutation Greater Than Target.py](Lexicographically%20Smallest%20Palindromic%20Permutation%20Greater%20Than%20Target.py) |
| [Minimum Time to Complete All Deliveries](https://leetcode.com/problems/minimum-time-to-complete-all-deliveries/) | 휴식 주기와 동시 실행 제약을 지킨 최소 완료 시각 구하기 | 최소공배수, 이분 탐색 | [Minimum Time to Complete All Deliveries.py](Minimum%20Time%20to%20Complete%20All%20Deliveries.py) |
| [Concatenate Non-Zero Digits and Multiply by Sum I](https://leetcode.com/problems/concatenate-non-zero-digits-and-multiply-by-sum-i/) | 0을 제외한 자릿수를 이어 붙인 수와 자릿수 합 곱하기 | 문자열 순회 (미완성) | [Q1. Concatenate Non-Zero Digits and Multiply by Sum I.py](Q1.%20Concatenate%20Non-Zero%20Digits%20and%20Multiply%20by%20Sum%20I.py) |
| [Find Maximum Balanced XOR Subarray Length](https://leetcode.com/problems/find-maximum-balanced-xor-subarray-length/) | XOR이 0이고 짝수와 홀수 수가 같은 최장 구간 길이 구하기 | 누적 XOR, 해시맵 | [Q2. Find Maximum Balanced XOR Subarray Length©leetcode.py](Q2.%20Find%20Maximum%20Balanced%20XOR%20Subarray%20Length%C2%A9leetcode.py) |
| [한 번의 교체 후 세 요소의 최대 곱](https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/) | 원소 하나를 지정 범위 값으로 바꿔 세 수 곱 최댓값 구하기 | 정렬, 최댓값 조합 | [한 번의 교체 후 세 요소의 최대 곱.py](%ED%95%9C%20%EB%B2%88%EC%9D%98%20%EA%B5%90%EC%B2%B4%20%ED%9B%84%20%EC%84%B8%20%EC%9A%94%EC%86%8C%EC%9D%98%20%EC%B5%9C%EB%8C%80%20%EA%B3%B1.py) |

## 아직 고치지 않은 풀이

| 파일 | 남은 문제 |
| --- | --- |
| `Q1. Concatenate Non-Zero Digits and Multiply by Sum I.py` | 빈 목록 검사가 앞에 있어 항상 0을 돌려줍니다. |

[전체 목록으로](../README.md)
