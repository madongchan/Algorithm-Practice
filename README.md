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

## CodinGame

| 문제 | 푼 방법 | 풀이 파일 |
| --- | --- | --- |
| Death First Search - Episode 1 | BFS, 큐, 딕셔너리 | [Node_Graph.cs](CodinGame/Algorithm/Death%20First%20Search%20-%20Episode%201/Node_Graph.cs) |
| Dwarfs standing on the shoulders of giants | 재귀 DFS, 딕셔너리 | [DFS_recursion.cs](CodinGame/Algorithm/Dwarfs%20standing%20on%20the%20shoulders%20of%20giants/DFS_recursion.cs) |
| Roller Coaster | 원형 큐, 딕셔너리 캐싱 | [RollerCoaster.cs](CodinGame/Algorithm/Roller%20Coaster/RollerCoaster.cs) |
| Scrabble | 딕셔너리, 완전 탐색 | [scrabble.cs](CodinGame/Scrabble/scrabble.cs) |
| SHADOWS OF THE KNIGHT | 2차원 이진 탐색 | [SHADOWS OF THE KNIGHT.cs](CodinGame/SHADOWS%20OF%20THE%20KNIGHT/SHADOWS%20OF%20THE%20KNIGHT.cs) |
| Super Computer | 정렬, 그리디 | [O(n log n).cs](CodinGame/Super%20Computer/O%28n%20log%20n%29.cs), [On^2.cs](CodinGame/Super%20Computer/On%5E2.cs) |
| TAN NETWORK | A*, 다익스트라 | [A star.cs](CodinGame/Algorithm/TAN%20NETWORK/A%20star.cs), [Dijkstra algorithm.cs](CodinGame/Algorithm/TAN%20NETWORK/Dijkstra%20algorithm.cs) |
| The Gift | 정렬, 그리디 | [The Gift.cs](CodinGame/The%20Gift/The%20Gift.cs) |
| War Card Game | 큐 시뮬레이션, 재귀 | [warcardgaem.cs](CodinGame/War%20Card%20Game/warcardgaem.cs) |

`CodinGame/Algorithm/Maze`는 문제 풀이가 아니라 콘솔 미로 길찾기 연습입니다.

## 백준

| 번호 | 문제 | 푼 방법 | 풀이 파일 |
| --- | --- | --- | --- |
| 1000 | A+B | 정수 입출력, 덧셈 | [1000.cpp](Baekjoon/C%2B%2B/1000.cpp) |
| 1001 | A-B | 정수 입출력, 뺄셈 | [1001.cpp](Baekjoon/C%2B%2B/1001.cpp) |
| 1008 | A/B | 정수 입출력, 나눗셈 | [1008.cpp](Baekjoon/C%2B%2B/1008.cpp), [1008.py](Baekjoon/Python/1008.py) |
| 1011 | Fly me to the Alpha Centauri | 제곱근 규칙 계산 | [1011.py](Baekjoon/Python/1011.py) |
| 1157 | 단어 공부 | Counter 빈도 계산 | [1157.py](Baekjoon/Python/1157.py) |
| 1181 | 단어 정렬 | 집합 중복 제거, 정렬 | [1181.py](Baekjoon/Python/1181.py) |
| 1546 | 평균 | 배열 최댓값, 평균 계산 | [1546.cpp](Baekjoon/C%2B%2B/1546.cpp) |
| 2557 | Hello World | 표준 문자열 출력 | [2557.cpp](Baekjoon/C%2B%2B/2557.cpp) |
| 2566 | 최댓값 | 투 포인터 연습 (미완성) | [2566.py](Baekjoon/Python/2566.py) |
| 2578 | 빙고 | 해시맵, 2차원 배열 | [2578.py](Baekjoon/Python/2578.py) |
| 2615 | 오목 | 4방향 완전 탐색 (미완성) | [2615.py](Baekjoon/Python/2615.py) |
| 6566 | 애너그램 그룹 | 해시맵, 문자열 정렬 | [6566.py](Baekjoon/Python/6566.py) |
| 10039 | 평균 점수 | 조건문, 평균 계산 | [10039.py](Baekjoon/Python/10039.py) |
| 10103 | 주사위 게임 | 반복문, 조건문 | [10103.py](Baekjoon/Python/10103.py) |
| 10174 | 팰린드롬 | 문자열 뒤집기 비교 | [10174.py](Baekjoon/Python/10174.py) |
| 10825 | 국영수 | 다중 조건 튜플 정렬 | [10825.py](Baekjoon/Python/10825.py) |
| 10869 | 사칙연산 | 정수 입출력, 사칙연산 | [10869.cpp](Baekjoon/C%2B%2B/10869.cpp) |
| 10926 | ??! | 문자열 입력, 연결 | [10926.cpp](Baekjoon/C%2B%2B/10926.cpp) |
| 10986 | 나머지 합 | 누적 합, 나머지, 조합 | [10986.cpp](Baekjoon/C%2B%2B/10986.cpp) |
| 10998 | A×B | 정수 입출력, 곱셈 | [10998.cpp](Baekjoon/C%2B%2B/10998.cpp) |
| 11659 | 구간 합 구하기 4 | 1차원 누적 합 배열 | [11659.cpp](Baekjoon/C%2B%2B/11659.cpp) |
| 11660 | 구간 합 구하기 5 | 2차원 누적 합 벡터 | [11660.cpp](Baekjoon/C%2B%2B/11660.cpp) |
| 11718 | 그대로 출력하기 | EOF까지 줄 단위 출력 | [11718.py](Baekjoon/Python/11718.py) |
| 11720 | 숫자의 합 | 문자열 순회, 합계 | [11720.cpp](Baekjoon/C%2B%2B/11720.cpp) |
| 13275 | 가장 긴 팰린드롬 부분 문자열 | 중심 확장, O(N^2) | [13275.py](Baekjoon/Python/13275.py) |
| 18108 | 1998년생인 내가 태국에서는 2541년생?! | 정수 입출력, 뺄셈 | [18108.cpp](Baekjoon/C%2B%2B/18108.cpp) |
| 20920 | 영어 단어 암기는 괴로워 | Counter, 다중 정렬 (미완성) | [20920.py](Baekjoon/Python/20920.py) |

## LeetCode

| 문제 | 푼 방법 | 풀이 파일 |
| --- | --- | --- |
| Find Missing Elements | 최소·최대 선형 탐색 | [Find Missing Elements.py](LeetCode/Find%20Missing%20Elements.py) |
| Lexicographically Smallest Palindromic Permutation Greater Than Target | Counter, 백트래킹 | [Lexicographically Smallest Palindromic Permutation Greater Than Target.py](LeetCode/Lexicographically%20Smallest%20Palindromic%20Permutation%20Greater%20Than%20Target.py) |
| Minimum Time to Complete All Deliveries | 최소공배수, 이분 탐색 | [Minimum Time to Complete All Deliveries.py](LeetCode/Minimum%20Time%20to%20Complete%20All%20Deliveries.py) |
| Q1. Concatenate Non-Zero Digits and Multiply by Sum I | 문자열 순회 (미완성) | [Q1. Concatenate Non-Zero Digits and Multiply by Sum I.py](LeetCode/Q1.%20Concatenate%20Non-Zero%20Digits%20and%20Multiply%20by%20Sum%20I.py) |
| Q2. Find Maximum Balanced XOR Subarray Length | 누적 XOR, 해시맵 | [Q2. Find Maximum Balanced XOR Subarray Length©leetcode.py](LeetCode/Q2.%20Find%20Maximum%20Balanced%20XOR%20Subarray%20Length©leetcode.py) |
| 한 번의 교체 후 세 요소의 최대 곱 | 정렬, 최댓값 조합 | [한 번의 교체 후 세 요소의 최대 곱.py](LeetCode/한%20번의%20교체%20후%20세%20요소의%20최대%20곱.py) |

## 『이것이 코딩 테스트다』

| 문제 | 푼 방법 | 풀이 파일 |
| --- | --- | --- |
| 문자의 재정렬 | 문자 분리, 정렬 | [문자의 재정렬.py](이것이%20코딩%20테스트다/구현%20유형%20문제/문자의%20재정렬.py) |
| 상하좌우 | 방향 배열 시뮬레이션 | [상하좌우.py](이것이%20코딩%20테스트다/구현%20유형%20문제/상하좌우.py) |
| 시각 | 3중 반복 완전 탐색 | [시각.py](이것이%20코딩%20테스트다/구현%20유형%20문제/시각.py) |
| 왕실의 나이트 | 8방향 배열 시뮬레이션 | [왕실의 나이트.py](이것이%20코딩%20테스트다/구현%20유형%20문제/왕실의%20나이트.py) |
| 음료수 얼려 먹기 | 재귀 DFS, 2차원 배열 | [음료수 얼려 먹기.py](이것이%20코딩%20테스트다/DFS%20%26%20BFS%20기초%20문제%20풀이/음료수%20얼려%20먹기.py) |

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
- 각 문제의 권리는 해당 사이트와 출판사에 있습니다.
