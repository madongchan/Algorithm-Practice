# CodinGame 풀이 (C#)

C#(.NET 6)으로 풀었습니다. 풀이 과정은 [블로그](https://onesside-world.tistory.com/category/%EC%95%8C%EA%B3%A0%EB%A6%AC%EC%A6%98%20%EA%B3%B5%EB%B6%80/codingame%20%EC%82%AC%EC%9D%B4%ED%8A%B8%20%EB%AC%B8%EC%A0%9C)에 있습니다.
`Algorithm/Algorithm.sln`을 Visual Studio로 열어 실행합니다.

## 대표 풀이

### Roller Coaster

- **문제:** 좌석 수 L(최대 10^7), 운행 횟수 C(최대 9·10^6), 대기 그룹 N(최대 1000)개가 주어집니다. 앞에서부터 그룹을 나누지 않고 태우며 내린 그룹은 줄 맨 뒤로 보냅니다. 한 명당 1을 벌 때 하루 총수입을 구합니다. ([원문](https://www.codingame.com/training/hard/roller-coaster))
- **단순한 방법:** 매 운행마다 대기열 앞에서 그룹을 하나씩 꺼내 태우면 O(C N)이 걸립니다. C와 N이 모두 커서 그대로 반복하면 시간이 부족합니다.
- **풀이:** 줄 순서가 바뀌지 않으므로 맨 앞 그룹 번호만 알면 이번 탑승 인원과 다음 맨 앞 번호가 정해집니다. 원형 큐를 직접 구현해 대기열을 관리하고, 처음 계산한 결과를 딕셔너리에 저장해 재사용합니다. 누적 합이 커서 BigInteger로 계산합니다.
- **시간 복잡도:** O(C N) 대신 O(N^2 + C)
- **코드:** [RollerCoaster.cs](Algorithm/Roller%20Coaster/RollerCoaster.cs)

### Super Computer

- **문제:** 시작일과 기간이 정해진 작업이 최대 10^5개 주어집니다. 컴퓨터는 한 번에 하나의 작업만 처리할 수 있습니다. 겹치지 않게 할 수 있는 작업의 최대 개수를 구합니다. ([원문](https://www.codingame.com/training/hard/super-computer))
- **단순한 방법:** 처음 풀이 On^2.cs처럼 작업마다 겹치는 작업을 찾아 지우면 O(N^2)이 걸립니다. 작업 수가 많아 이 방식은 시간 안에 끝나지 않습니다.
- **풀이:** 끝나는 날이 빠른 순서로 작업을 정렬합니다. 이전 작업과 겹치지 않는 작업이라면 순서대로 선택합니다. 일찍 끝나는 작업을 고를수록 이후에 남는 날이 많기 때문입니다.
- **시간 복잡도:** O(N^2) 대신 O(N log N)
- **코드:** [O(n log n).cs](Super%20Computer/O%28n%20log%20n%29.cs), [On^2.cs](Super%20Computer/On%5E2.cs)

### SHADOWS OF THE KNIGHT

- **문제:** 가로 W, 세로 H(각 최대 10^4) 크기의 격자 공간이 주어집니다. 목표가 있는 위아래와 좌우 방향만 듣고 제한된 횟수 안에 목표 위치를 찾습니다. ([원문](https://www.codingame.com/training/medium/shadows-of-the-knight-episode-1))
- **단순한 방법:** 방향을 들을 때마다 한 칸씩 이동하면 제한 횟수를 넘깁니다. 격자 크기가 커서 후보 범위를 빠르게 줄여야 합니다.
- **풀이:** 방향을 들을 때마다 가로와 세로의 범위를 따로 줄입니다. 두 축을 동시에 줄이면서 매번 가운데로 이동하는 2차원 이진 탐색을 수행합니다. O(log max(W, H))번 안에 찾습니다.
- **시간 복잡도:** 한 칸씩 이동하는 방식 대신 O(log max(W, H))
- **코드:** [SHADOWS OF THE KNIGHT.cs](SHADOWS%20OF%20THE%20KNIGHT/SHADOWS%20OF%20THE%20KNIGHT.cs)

### The Gift

- **문제:** N명의 예산과 선물 값 C가 주어집니다. 낼 수 없으면 IMPOSSIBLE을 출력합니다. 낼 수 있으면 가장 많이 내는 사람의 금액이 가장 작도록 나눈 금액을 오름차순으로 출력합니다. ([원문](https://www.codingame.com/training/medium/the-gift))
- **단순한 방법:** 선물 값을 똑같이 나누면 예산이 모자란 사람이 생깁니다. 개인별 예산을 반영하지 않으면 올바르게 나눌 수 없습니다.
- **풀이:** 예산을 오름차순으로 정렬해 예산이 적은 사람부터 낼 금액을 정합니다. 남은 금액을 남은 사람 수로 나눈 값과 본인 예산 중 작은 쪽을 냅니다. 모자란 차액은 뒤의 사람들이 나눠 부담하므로 최대 분담액이 최소화됩니다.
- **시간 복잡도:** 단순 균등 분할은 오답, 정렬 포함 O(N log N)
- **코드:** [The Gift.cs](The%20Gift/The%20Gift.cs)

## 전체 문제

| 문제 | 요약 | 푼 방법 | 풀이 파일 |
| --- | --- | --- | --- |
| [Death First Search - Episode 1](https://www.codingame.com/training/medium/death-first-search-episode-1) | 매 차례 간선 하나를 끊어 대상의 출구 도달 막기 | BFS, 큐, 딕셔너리 | [Node_Graph.cs](Algorithm/Death%20First%20Search%20-%20Episode%201/Node_Graph.cs) |
| [Dwarfs standing on the shoulders of giants](https://www.codingame.com/training/medium/dwarfs-standing-on-the-shoulders-of-giants) | 방향성 영향 관계 그래프에서 가장 긴 경로 길이 구하기 | 재귀 DFS, 딕셔너리 | [DFS_recursion.cs](Algorithm/Dwarfs%20standing%20on%20the%20shoulders%20of%20giants/DFS_recursion.cs) |
| [Roller Coaster](https://www.codingame.com/training/hard/roller-coaster) | 순환 대기열과 정원 제한을 적용해 하루 총 수입 구하기 | 원형 큐, 딕셔너리 캐싱 | [RollerCoaster.cs](Algorithm/Roller%20Coaster/RollerCoaster.cs) |
| [Scrabble](https://www.codingame.com/training/medium/scrabble) | 주어진 글자 7개로 만들 수 있는 최고 점수 단어 찾기 | 딕셔너리, 완전 탐색 | [scrabble.cs](Scrabble/scrabble.cs) |
| [SHADOWS OF THE KNIGHT](https://www.codingame.com/training/medium/shadows-of-the-knight-episode-1) | 방향 단서만 받아 제한 횟수 안에 격자 내 목표 위치 찾기 | 2차원 이진 탐색 | [SHADOWS OF THE KNIGHT.cs](SHADOWS%20OF%20THE%20KNIGHT/SHADOWS%20OF%20THE%20KNIGHT.cs) |
| [Super Computer](https://www.codingame.com/training/hard/super-computer) | 겹치지 않게 선택할 수 있는 작업의 최대 개수 구하기 | 정렬, 그리디 | [O(n log n).cs](Super%20Computer/O%28n%20log%20n%29.cs), [On^2.cs](Super%20Computer/On%5E2.cs) |
| [TAN NETWORK](https://www.codingame.com/training/hard/tan-network) | 정류장 연결 정보로 출발지와 도착지 사이 최단 경로 구하기 | A*, 다익스트라 | [A star.cs](Algorithm/TAN%20NETWORK/A%20star.cs), [Dijkstra algorithm.cs](Algorithm/TAN%20NETWORK/Dijkstra%20algorithm.cs) |
| [The Gift](https://www.codingame.com/training/medium/the-gift) | 예산 한도를 지켜 최대 분담액이 최소가 되도록 비용 나누기 | 정렬, 그리디 | [The Gift.cs](The%20Gift/The%20Gift.cs) |
| [War Card Game](https://www.codingame.com/training/medium/winamax-battle) | 규칙대로 카드를 겨뤄 승자와 진행된 라운드 수 구하기 | 큐 시뮬레이션, 재귀 | [warcardgaem.cs](War%20Card%20Game/warcardgaem.cs) |

`Algorithm/Maze`는 문제 풀이가 아니라 콘솔 미로 길찾기 연습입니다.

[전체 목록으로](../README.md)
