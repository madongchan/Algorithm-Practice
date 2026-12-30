# 알고리즘 풀이 모음

CodinGame, 백준, LeetCode, 『이것이 코딩 테스트다』 문제를 푼 코드입니다.
언어별 페이지에 문제 요약, 푼 방법, 코드 링크가 있습니다.

## 언어별로 보기

| 언어 | 풀이 | 문제 수 | 기간 |
| --- | --- | --- | --- |
| **C#** | [CodinGame](CodinGame/README.md) | 9 | 2023.04 ~ 2023.06 |
| **C++** | [백준](Baekjoon/C%2B%2B/README.md) | 13 | 2025.04 ~ 2025.09 |
| **Python** | [백준](Baekjoon/Python/README.md) | 15 | 2025.09 ~ 2025.11 |
| **Python** | [LeetCode](LeetCode/README.md) | 6 | 2025.11 ~ 2025.12 |
| **Python** | [이것이 코딩 테스트다](%EC%9D%B4%EA%B2%83%EC%9D%B4%20%EC%BD%94%EB%94%A9%20%ED%85%8C%EC%8A%A4%ED%8A%B8%EB%8B%A4/README.md) | 5 | 2025.12 |

## 대표 풀이

문제 이름을 누르면 문제 설명과 풀이 과정이 나옵니다.
여덟 개 모두 무작위 입력으로 실행해 답이 맞는지 확인했습니다.

| 문제 | 언어 | 핵심 | 시간 복잡도 |
| --- | --- | --- | --- |
| [나머지 합](Baekjoon/C%2B%2B/README.md#10986-%EB%82%98%EB%A8%B8%EC%A7%80-%ED%95%A9) | C++ | 누적 합의 나머지가 같은 두 지점 세기 | O(N + M) |
| [구간 합 구하기 5](Baekjoon/C%2B%2B/README.md#11660-%EA%B5%AC%EA%B0%84-%ED%95%A9-%EA%B5%AC%ED%95%98%EA%B8%B0-5) | C++ | 2차원 누적 합 | O(N^2 + M) |
| [Minimum Time to Complete All Deliveries](LeetCode/README.md#minimum-time-to-complete-all-deliveries) | Python | 답을 이분 탐색 | O(log(d1 + d2)) |
| [Find Maximum Balanced XOR Subarray Length](LeetCode/README.md#find-maximum-balanced-xor-subarray-length) | Python | 누적 상태를 해시맵에 저장 | O(N) |
| [Roller Coaster](CodinGame/README.md#roller-coaster) | C# | 한 번 계산한 운행 결과 재사용 | O(N^2 + C) |
| [Super Computer](CodinGame/README.md#super-computer) | C# | 빨리 끝나는 작업부터 고르기 | O(N log N) |
| [SHADOWS OF THE KNIGHT](CodinGame/README.md#shadows-of-the-knight) | C# | 2차원 이진 탐색 | O(log max(W, H)) |
| [The Gift](CodinGame/README.md#the-gift) | C# | 예산이 적은 사람부터 나누기 | O(N log N) |

## 참고

- 문제 요약은 원문을 옮기지 않고 새로 썼고, 정확한 조건은 원문 링크에 있습니다.
- 각 문제의 권리는 해당 사이트와 출판사에 있습니다.
