# 알고리즘 풀이 모음

알고리즘 문제 풀이와 학습 코드를 정리한 저장소입니다.  
CodinGame, 백준, LeetCode, 『이것이 코딩 테스트다』 풀이를 담고 있습니다.

## 모음

| 폴더 | 문제 수 | 언어 | 기간 |
| --- | --- | --- | --- |
| [CodinGame/](CodinGame/) | 9 | C# (.NET 6) | 2023.04 ~ 2023.06 |
| [Baekjoon/](Baekjoon/) | 27 | C++, Python | 2025.04 ~ 2025.11 |
| [LeetCode/](LeetCode/) | 6 | Python | 2025.11 ~ 2025.12 |
| [이것이 코딩 테스트다/](이것이%20코딩%20테스트다/) | 5 | Python | 2025.12 |

## 대표 풀이

문제를 단순하게 풀었을 때의 한계와, 그것을 어떻게 풀었는지 적었습니다.
여덟 개 모두 무작위 입력으로 실행해 답이 맞는지 확인했습니다.

### 백준 10986 나머지 합

- **문제:** 최대 10^6개인 수 N개와 정수 M(최대 10^3)이 주어집니다. 연속된 구간의 합이 M으로 나누어떨어지는 구간의 총개수를 구합니다. ([원문](https://www.acmicpc.net/problem/10986))
- **단순한 방법:** 가능한 모든 연속 구간을 직접 확인하면 시간 복잡도가 O(N^2)이 됩니다. N의 범위가 커서 시간 안에 끝나지 않습니다.
- **풀이:** 두 지점의 누적 합을 M으로 나눈 나머지가 같으면 그 사이 구간의 합은 M으로 나누어떨어집니다. 시작 전 나머지 0을 하나 포함해 각 나머지가 나온 횟수를 셉니다. 같은 나머지 중에서 두 지점을 고르는 조합 n(n-1)/2를 모두 더해 답을 구합니다.
- **시간 복잡도:** O(N^2) 대신 O(N + M)
- **코드:** [10986.cpp](Baekjoon/C%2B%2B/10986.cpp)

### 백준 11660 구간 합 구하기 5

- **문제:** 최대 크기 1024인 N×N 표가 주어집니다. 직사각형 영역의 합을 묻는 질문 M개(최대 10^5)에 각각 답합니다. ([원문](https://www.acmicpc.net/problem/11660))
- **단순한 방법:** 질문이 들어올 때마다 해당 영역의 칸을 모두 더하면 O(M N^2)이 걸립니다. 표 크기와 질문 수가 커서 매번 합산할 수 없습니다.
- **풀이:** 표의 2차원 누적 합 배열 S를 미리 계산합니다. 질문마다 S[x2][y2]에서 S[x1-1][y2]와 S[x2][y1-1]을 빼 영역 밖을 제외합니다. 이때 겹쳐서 두 번 빠진 S[x1-1][y1-1]을 한 번 더해 원하는 합을 구합니다.
- **시간 복잡도:** O(M N^2) 대신 O(N^2 + M)
- **코드:** [11660.cpp](Baekjoon/C%2B%2B/11660.cpp)

### LeetCode Minimum Time to Complete All Deliveries

- **문제:** 드론 두 대가 각각 d1개, d2개의 배달을 수행하며 배달 하나에는 1시간이 걸립니다. 드론 i는 r_i의 배수 시각에 충전으로 쉬며, 같은 시각에는 한 대만 배달할 수 있습니다. 모든 배달이 끝나는 가장 이른 시각을 구합니다. ([원문](https://leetcode.com/problems/minimum-time-to-complete-all-deliveries/))
- **단순한 방법:** 시각을 하나씩 늘리며 완료 가능 여부를 따지면 연산이 너무 많습니다. 배달 수가 최대 10^9이므로 차례로 확인해서는 해결할 수 없습니다.
- **풀이:** 시각 T 안에 완료할 수 있으면 더 긴 시각도 항상 가능하므로 답을 이분 탐색합니다. 각 드론의 가용 시간 조건인 T - T/r1 >= d1과 T - T/r2 >= d2를 확인합니다. 둘 다 쉬는 최소공배수 배수 시각을 뺀 T - T/lcm >= d1 + d2 조건까지 모두 통과하는 최소 T를 찾습니다.
- **시간 복잡도:** 선형 탐색 대신 O(log(d1 + d2))
- **코드:** [Minimum Time to Complete All Deliveries.py](LeetCode/Minimum%20Time%20to%20Complete%20All%20Deliveries.py)

### LeetCode Find Maximum Balanced XOR Subarray Length

- **문제:** 최대 길이 10^5인 배열이 주어집니다. 구간 원소의 XOR이 0이고 짝수와 홀수의 개수가 같은 가장 긴 연속 구간의 길이를 구합니다. ([원문](https://leetcode.com/problems/find-maximum-balanced-xor-subarray-length/))
- **단순한 방법:** 모든 연속 구간의 XOR과 홀짝 개수를 직접 세면 O(N^2)이 됩니다. 배열 크기가 커서 모든 쌍을 비교할 수 없습니다.
- **풀이:** 누적 XOR과 홀수 수에서 짝수 수를 뺀 값을 하나의 상태로 묶습니다. 이 상태가 같은 두 지점 사이는 XOR이 0이고 홀수와 짝수 개수가 같습니다. 각 상태가 처음 나온 위치만 해시맵에 저장하고 같은 상태를 다시 만날 때 거리를 계산해 최댓값을 갱신합니다.
- **시간 복잡도:** O(N^2) 대신 O(N)
- **코드:** [Q2. Find Maximum Balanced XOR Subarray Length©leetcode.py](LeetCode/Q2.%20Find%20Maximum%20Balanced%20XOR%20Subarray%20Length©leetcode.py)

### CodinGame Roller Coaster

- **문제:** 좌석 수 L(최대 10^7), 운행 횟수 C(최대 9·10^6), 대기 그룹 N(최대 1000)개가 주어집니다. 앞에서부터 그룹을 나누지 않고 태우며 내린 그룹은 줄 맨 뒤로 보냅니다. 한 명당 1을 벌 때 하루 총수입을 구합니다. ([원문](https://www.codingame.com/training/hard/roller-coaster))
- **단순한 방법:** 매 운행마다 대기열 앞에서 그룹을 하나씩 꺼내 태우면 O(C N)이 걸립니다. C와 N이 모두 커서 그대로 반복하면 시간이 부족합니다.
- **풀이:** 줄 순서가 바뀌지 않으므로 맨 앞 그룹 번호만 알면 이번 탑승 인원과 다음 맨 앞 번호가 정해집니다. 원형 큐를 직접 구현해 대기열을 관리하고, 처음 계산한 결과를 딕셔너리에 저장해 재사용합니다. 누적 합이 커서 BigInteger로 계산합니다.
- **시간 복잡도:** O(C N) 대신 O(N^2 + C)
- **코드:** [RollerCoaster.cs](CodinGame/Algorithm/Roller%20Coaster/RollerCoaster.cs)

### CodinGame Super Computer

- **문제:** 시작일과 기간이 정해진 작업이 최대 10^5개 주어집니다. 컴퓨터는 한 번에 하나의 작업만 처리할 수 있습니다. 겹치지 않게 할 수 있는 작업의 최대 개수를 구합니다. ([원문](https://www.codingame.com/training/hard/super-computer))
- **단순한 방법:** 처음 풀이 On^2.cs처럼 작업마다 겹치는 작업을 찾아 지우면 O(N^2)이 걸립니다. 작업 수가 많아 이 방식은 시간 안에 끝나지 않습니다.
- **풀이:** 끝나는 날이 빠른 순서로 작업을 정렬합니다. 이전 작업과 겹치지 않는 작업이라면 순서대로 선택합니다. 일찍 끝나는 작업을 고를수록 이후에 남는 날이 많기 때문입니다.
- **시간 복잡도:** O(N^2) 대신 O(N log N)
- **코드:** [O(n log n).cs](CodinGame/Super%20Computer/O%28n%20log%20n%29.cs), [On^2.cs](CodinGame/Super%20Computer/On%5E2.cs)

### CodinGame SHADOWS OF THE KNIGHT

- **문제:** 가로 W, 세로 H(각 최대 10^4) 크기의 격자 공간이 주어집니다. 목표가 있는 위아래와 좌우 방향만 듣고 제한된 횟수 안에 목표 위치를 찾습니다. ([원문](https://www.codingame.com/training/medium/shadows-of-the-knight-episode-1))
- **단순한 방법:** 방향을 들을 때마다 한 칸씩 이동하면 제한 횟수를 넘깁니다. 격자 크기가 커서 후보 범위를 빠르게 줄여야 합니다.
- **풀이:** 방향을 들을 때마다 가로와 세로의 범위를 따로 줄입니다. 두 축을 동시에 줄이면서 매번 가운데로 이동하는 2차원 이진 탐색을 수행합니다. O(log max(W, H))번 안에 찾습니다.
- **시간 복잡도:** 한 칸씩 이동하는 방식 대신 O(log max(W, H))
- **코드:** [SHADOWS OF THE KNIGHT.cs](CodinGame/SHADOWS%20OF%20THE%20KNIGHT/SHADOWS%20OF%20THE%20KNIGHT.cs)

### CodinGame The Gift

- **문제:** N명의 예산과 선물 값 C가 주어집니다. 낼 수 없으면 IMPOSSIBLE을 출력합니다. 낼 수 있으면 가장 많이 내는 사람의 금액이 가장 작도록 나눈 금액을 오름차순으로 출력합니다. ([원문](https://www.codingame.com/training/medium/the-gift))
- **단순한 방법:** 선물 값을 똑같이 나누면 예산이 모자란 사람이 생깁니다. 개인별 예산을 반영하지 않으면 올바르게 나눌 수 없습니다.
- **풀이:** 예산을 오름차순으로 정렬해 예산이 적은 사람부터 낼 금액을 정합니다. 남은 금액을 남은 사람 수로 나눈 값과 본인 예산 중 작은 쪽을 냅니다. 모자란 차액은 뒤의 사람들이 나눠 부담하므로 최대 분담액이 최소화됩니다.
- **시간 복잡도:** 단순 균등 분할은 오답, 정렬 포함 O(N log N)
- **코드:** [The Gift.cs](CodinGame/The%20Gift/The%20Gift.cs)

## CodinGame

| 문제 | 요약 | 푼 방법 | 풀이 파일 |
| --- | --- | --- | --- |
| [Death First Search - Episode 1](https://www.codingame.com/training/medium/death-first-search-episode-1) | 매 차례 간선 하나를 끊어 대상의 출구 도달 막기 | BFS, 큐, 딕셔너리 | [Node_Graph.cs](CodinGame/Algorithm/Death%20First%20Search%20-%20Episode%201/Node_Graph.cs) |
| [Dwarfs standing on the shoulders of giants](https://www.codingame.com/training/medium/dwarfs-standing-on-the-shoulders-of-giants) | 방향성 영향 관계 그래프에서 가장 긴 경로 길이 구하기 | 재귀 DFS, 딕셔너리 | [DFS_recursion.cs](CodinGame/Algorithm/Dwarfs%20standing%20on%20the%20shoulders%20of%20giants/DFS_recursion.cs) |
| [Roller Coaster](https://www.codingame.com/training/hard/roller-coaster) | 순환 대기열과 정원 제한을 적용해 하루 총 수입 구하기 | 원형 큐, 딕셔너리 캐싱 | [RollerCoaster.cs](CodinGame/Algorithm/Roller%20Coaster/RollerCoaster.cs) |
| [Scrabble](https://www.codingame.com/training/medium/scrabble) | 주어진 글자 7개로 만들 수 있는 최고 점수 단어 찾기 | 딕셔너리, 완전 탐색 | [scrabble.cs](CodinGame/Scrabble/scrabble.cs) |
| [SHADOWS OF THE KNIGHT](https://www.codingame.com/training/medium/shadows-of-the-knight-episode-1) | 방향 단서만 받아 제한 횟수 안에 격자 내 목표 위치 찾기 | 2차원 이진 탐색 | [SHADOWS OF THE KNIGHT.cs](CodinGame/SHADOWS%20OF%20THE%20KNIGHT/SHADOWS%20OF%20THE%20KNIGHT.cs) |
| [Super Computer](https://www.codingame.com/training/hard/super-computer) | 겹치지 않게 선택할 수 있는 작업의 최대 개수 구하기 | 정렬, 그리디 | [O(n log n).cs](CodinGame/Super%20Computer/O%28n%20log%20n%29.cs), [On^2.cs](CodinGame/Super%20Computer/On%5E2.cs) |
| [TAN NETWORK](https://www.codingame.com/training/hard/tan-network) | 정류장 연결 정보로 출발지와 도착지 사이 최단 경로 구하기 | A*, 다익스트라 | [A star.cs](CodinGame/Algorithm/TAN%20NETWORK/A%20star.cs), [Dijkstra algorithm.cs](CodinGame/Algorithm/TAN%20NETWORK/Dijkstra%20algorithm.cs) |
| [The Gift](https://www.codingame.com/training/medium/the-gift) | 예산 한도를 지켜 최대 분담액이 최소가 되도록 비용 나누기 | 정렬, 그리디 | [The Gift.cs](CodinGame/The%20Gift/The%20Gift.cs) |
| [War Card Game](https://www.codingame.com/training/medium/winamax-battle) | 규칙대로 카드를 겨뤄 승자와 진행된 라운드 수 구하기 | 큐 시뮬레이션, 재귀 | [warcardgaem.cs](CodinGame/War%20Card%20Game/warcardgaem.cs) |

`CodinGame/Algorithm/Maze`는 문제 풀이가 아니라 콘솔 미로 길찾기 연습입니다.

## 백준

| 번호 | 문제 | 요약 | 푼 방법 | 풀이 파일 |
| --- | --- | --- | --- | --- |
| 1000 | [A+B](https://www.acmicpc.net/problem/1000) | 두 정수를 입력받아 합을 계산해 출력하기 | 정수 입출력, 덧셈 | [1000.cpp](Baekjoon/C%2B%2B/1000.cpp) |
| 1001 | [A-B](https://www.acmicpc.net/problem/1001) | 두 정수를 입력받아 차를 계산해 출력하기 | 정수 입출력, 뺄셈 | [1001.cpp](Baekjoon/C%2B%2B/1001.cpp) |
| 1008 | [A/B](https://www.acmicpc.net/problem/1008) | 두 정수를 입력받아 나눗셈 결과를 출력하기 | 정수 입출력, 나눗셈 | [1008.cpp](Baekjoon/C%2B%2B/1008.cpp), [1008.py](Baekjoon/Python/1008.py) |
| 1011 | [Fly me to the Alpha Centauri](https://www.acmicpc.net/problem/1011) | 직전 이동 거리와 1 이내로만 바꿔 가며 목표까지 가는 최소 이동 횟수 구하기 | 제곱근 규칙 계산 | [1011.py](Baekjoon/Python/1011.py) |
| 1157 | [단어 공부](https://www.acmicpc.net/problem/1157) | 단어에서 대소문자 구분 없이 가장 많이 쓰인 알파벳 찾기 | Counter 빈도 계산 | [1157.py](Baekjoon/Python/1157.py) |
| 1181 | [단어 정렬](https://www.acmicpc.net/problem/1181) | 중복을 제거한 단어를 길이순과 사전순으로 정렬해 출력하기 | 집합 중복 제거, 정렬 | [1181.py](Baekjoon/Python/1181.py) |
| 1546 | [평균](https://www.acmicpc.net/problem/1546) | 최댓값 기준으로 점수를 다시 계산해 새 평균 구하기 | 배열 최댓값, 평균 계산 | [1546.cpp](Baekjoon/C%2B%2B/1546.cpp) |
| 2557 | [Hello World](https://www.acmicpc.net/problem/2557) | 지정된 영문 인사 문구 한 줄 출력하기 | 표준 문자열 출력 | [2557.cpp](Baekjoon/C%2B%2B/2557.cpp) |
| 2566 | 최댓값 | 문제 번호와 다른 연습 코드 | 투 포인터 연습 (미완성) | [2566.py](Baekjoon/Python/2566.py) |
| 2578 | [빙고](https://www.acmicpc.net/problem/2578) | 부르는 수를 차례로 지워 세 줄이 완성되는 것이 몇 번째 수인지 구하기 | 해시맵, 2차원 배열 | [2578.py](Baekjoon/Python/2578.py) |
| 2615 | [오목](https://www.acmicpc.net/problem/2615) | 격자에서 같은 색 다섯 알이 연속된 위치와 색 출력하기 | 4방향 완전 탐색 (미완성) | [2615.py](Baekjoon/Python/2615.py) |
| 6566 | [애너그램 그룹](https://www.acmicpc.net/problem/6566) | 입력 단어를 애너그램끼리 묶어 큰 그룹부터 출력하기 | 해시맵, 문자열 정렬 | [6566.py](Baekjoon/Python/6566.py) |
| 10039 | [평균 점수](https://www.acmicpc.net/problem/10039) | 하한 미달 점수를 보정한 뒤 다섯 점수의 평균 출력하기 | 조건문, 평균 계산 | [10039.py](Baekjoon/Python/10039.py) |
| 10103 | [주사위 게임](https://www.acmicpc.net/problem/10103) | 매 회차 두 수의 크기를 비교해 두 사람의 남은 점수 구하기 | 반복문, 조건문 | [10103.py](Baekjoon/Python/10103.py) |
| 10174 | [팰린드롬](https://www.acmicpc.net/problem/10174) | 각 문장이 앞뒤로 똑같은 대칭 문자열인지 판별하기 | 문자열 뒤집기 비교 | [10174.py](Baekjoon/Python/10174.py) |
| 10825 | [국영수](https://www.acmicpc.net/problem/10825) | 여러 과목 점수와 이름 조건에 맞춰 학생 명단 정렬하기 | 다중 조건 튜플 정렬 | [10825.py](Baekjoon/Python/10825.py) |
| 10869 | [사칙연산](https://www.acmicpc.net/problem/10869) | 두 정수의 덧셈과 뺄셈, 곱셈, 몫, 나머지 출력하기 | 정수 입출력, 사칙연산 | [10869.cpp](Baekjoon/C%2B%2B/10869.cpp) |
| 10926 | [??!](https://www.acmicpc.net/problem/10926) | 입력된 문자열 뒤에 특정 기호를 이어 붙여 출력하기 | 문자열 입력, 연결 | [10926.cpp](Baekjoon/C%2B%2B/10926.cpp) |
| 10986 | [나머지 합](https://www.acmicpc.net/problem/10986) | 연속 구간 합이 주어진 수로 나누어떨어지는 개수 구하기 | 누적 합, 나머지, 조합 | [10986.cpp](Baekjoon/C%2B%2B/10986.cpp) |
| 10998 | [A×B](https://www.acmicpc.net/problem/10998) | 두 정수를 입력받아 곱한 값을 계산해 출력하기 | 정수 입출력, 곱셈 | [10998.cpp](Baekjoon/C%2B%2B/10998.cpp) |
| 11659 | [구간 합 구하기 4](https://www.acmicpc.net/problem/11659) | 주어진 수열에서 여러 구간의 합을 빠르게 구하기 | 1차원 누적 합 배열 | [11659.cpp](Baekjoon/C%2B%2B/11659.cpp) |
| 11660 | [구간 합 구하기 5](https://www.acmicpc.net/problem/11660) | 2차원 격자에서 요청한 직사각형 영역의 합 구하기 | 2차원 누적 합 벡터 | [11660.cpp](Baekjoon/C%2B%2B/11660.cpp) |
| 11718 | [그대로 출력하기](https://www.acmicpc.net/problem/11718) | 입력이 끝날 때까지 받은 내용을 변형 없이 출력하기 | EOF까지 줄 단위 출력 | [11718.py](Baekjoon/Python/11718.py) |
| 11720 | [숫자의 합](https://www.acmicpc.net/problem/11720) | 이어진 숫자 문자열의 각 자릿수를 모두 더해 출력하기 | 문자열 순회, 합계 | [11720.cpp](Baekjoon/C%2B%2B/11720.cpp) |
| 13275 | [가장 긴 팰린드롬 부분 문자열](https://www.acmicpc.net/problem/13275) | 문자열 안에서 가장 긴 대칭 부분 문자열 길이 구하기 | 중심 확장, O(N^2) | [13275.py](Baekjoon/Python/13275.py) |
| 18108 | [1998년생인 내가 태국에서는 2541년생?!](https://www.acmicpc.net/problem/18108) | 불기 연도를 입력받아 서기 연도로 변환해 출력하기 | 정수 입출력, 뺄셈 | [18108.cpp](Baekjoon/C%2B%2B/18108.cpp) |
| 20920 | [영단어 암기는 괴로워](https://www.acmicpc.net/problem/20920) | 길이가 M 이상인 단어를 빈도, 길이, 사전순으로 정렬해 출력하기 | Counter, 다중 정렬 (미완성) | [20920.py](Baekjoon/Python/20920.py) |

## LeetCode

| 문제 | 요약 | 푼 방법 | 풀이 파일 |
| --- | --- | --- | --- |
| [Find Missing Elements](https://leetcode.com/problems/find-missing-elements/) | 배열 최솟값과 최댓값 사이에서 빠진 정수 목록 찾기 | 최소·최대 선형 탐색 | [Find Missing Elements.py](LeetCode/Find%20Missing%20Elements.py) |
| [Lexicographically Smallest Palindromic Permutation Greater Than Target](https://leetcode.com/problems/lexicographically-smallest-palindromic-permutation-greater-than-target/) | 글자를 재배열해 목표 문자열보다 큰 팰린드롬 중 가장 작은 것 만들기 | Counter, 백트래킹 | [Lexicographically Smallest Palindromic Permutation Greater Than Target.py](LeetCode/Lexicographically%20Smallest%20Palindromic%20Permutation%20Greater%20Than%20Target.py) |
| [Minimum Time to Complete All Deliveries](https://leetcode.com/problems/minimum-time-to-complete-all-deliveries/) | 휴식 주기와 동시 실행 제약을 지킨 최소 완료 시각 구하기 | 최소공배수, 이분 탐색 | [Minimum Time to Complete All Deliveries.py](LeetCode/Minimum%20Time%20to%20Complete%20All%20Deliveries.py) |
| [Concatenate Non-Zero Digits and Multiply by Sum I](https://leetcode.com/problems/concatenate-non-zero-digits-and-multiply-by-sum-i/) | 0을 제외한 자릿수를 이어 붙인 수와 자릿수 합 곱하기 | 문자열 순회 (미완성) | [Q1. Concatenate Non-Zero Digits and Multiply by Sum I.py](LeetCode/Q1.%20Concatenate%20Non-Zero%20Digits%20and%20Multiply%20by%20Sum%20I.py) |
| [Find Maximum Balanced XOR Subarray Length](https://leetcode.com/problems/find-maximum-balanced-xor-subarray-length/) | XOR이 0이고 짝수와 홀수 수가 같은 최장 구간 길이 구하기 | 누적 XOR, 해시맵 | [Q2. Find Maximum Balanced XOR Subarray Length©leetcode.py](LeetCode/Q2.%20Find%20Maximum%20Balanced%20XOR%20Subarray%20Length©leetcode.py) |
| [한 번의 교체 후 세 요소의 최대 곱](https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/) | 원소 하나를 지정 범위 값으로 바꿔 세 수 곱 최댓값 구하기 | 정렬, 최댓값 조합 | [한 번의 교체 후 세 요소의 최대 곱.py](LeetCode/한%20번의%20교체%20후%20세%20요소의%20최대%20곱.py) |

## 『이것이 코딩 테스트다』

| 문제 | 요약 | 푼 방법 | 풀이 파일 |
| --- | --- | --- | --- |
| 문자의 재정렬 | 문자를 오름차순 정렬하고 숫자의 합을 뒤에 붙여 출력하기 | 문자 분리, 정렬 | [문자의 재정렬.py](이것이%20코딩%20테스트다/구현%20유형%20문제/문자의%20재정렬.py) |
| 상하좌우 | 격자 범위 안에서 이동 명령을 수행한 최종 좌표 구하기 | 방향 배열 시뮬레이션 | [상하좌우.py](이것이%20코딩%20테스트다/구현%20유형%20문제/상하좌우.py) |
| 시각 | 00시 00분 00초~N시 59분 59초 중 3이 포함된 시각 수 구하기 | 3중 반복 완전 탐색 | [시각.py](이것이%20코딩%20테스트다/구현%20유형%20문제/시각.py) |
| 왕실의 나이트 | 체스판 위 나이트가 이동할 수 있는 경우의 수 구하기 | 8방향 배열 시뮬레이션 | [왕실의 나이트.py](이것이%20코딩%20테스트다/구현%20유형%20문제/왕실의%20나이트.py) |
| 음료수 얼려 먹기 | 격자에서 빈칸이 상하좌우로 연결된 영역의 개수 구하기 | 재귀 DFS, 2차원 배열 | [음료수 얼려 먹기.py](이것이%20코딩%20테스트다/DFS%20%26%20BFS%20기초%20문제%20풀이/음료수%20얼려%20먹기.py) |

## 아직 고치지 않은 풀이

| 파일 | 남은 문제 |
| --- | --- |
| `Baekjoon/C++/1008.cpp` | 정수 나눗셈이라 소수점이 버려집니다. `1008.py`는 실수로 나눕니다. |
| `Baekjoon/Python/2566.py` | 문제 번호와 다른 연습 코드이고 들여쓰기 오류가 있습니다. |
| `Baekjoon/Python/2615.py` | 함수 밖에 `return`이 있어 실행되지 않습니다. |
| `Baekjoon/Python/20920.py` | 정렬한 뒤 `set`으로 중복을 없애 순서가 섞입니다. |
| `LeetCode/Q1. Concatenate Non-Zero Digits and Multiply by Sum I.py` | 빈 목록 검사가 앞에 있어 항상 0을 돌려줍니다. |

## 실행 방법

- CodinGame은 `CodinGame/Algorithm/Algorithm.sln`을 Visual Studio로 열어 실행합니다.
- 백준 풀이는 파일 하나씩 컴파일하거나 실행합니다.
- LeetCode 풀이는 `Solution` 클래스만 있으므로 사이트에 붙여 넣어 실행합니다.

## 참고

- CodinGame 풀이 과정은 [블로그](https://onesside-world.tistory.com/category/%EC%95%8C%EA%B3%A0%EB%A6%AC%EC%A6%98%20%EA%B3%B5%EB%B6%80/codingame%20%EC%82%AC%EC%9D%B4%ED%8A%B8%20%EB%AC%B8%EC%A0%9C)에 정리했습니다.
- 문제 요약은 원문을 옮기지 않고 새로 썼고, 정확한 조건은 원문 링크에 있습니다.
- 각 문제의 권리는 해당 사이트와 출판사에 있습니다.
