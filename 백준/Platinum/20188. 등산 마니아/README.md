# [Platinum V] 등산 마니아 - 20188 

[문제 링크](https://acmicpc.net/problem/20188) 

### 성능 요약

메모리: 30020 KB, 시간: 236 ms, 언어: C++20, 점수: 100점

### 분류

깊이 우선 탐색, 다이나믹 프로그래밍, 그래프, 그래프 탐색, 수학, 트리, 트리DP

### 제출 일자

2022년 04월 03일 13:32:55

### 문제 설명

<p>동네 뒷 산에는 등산로가 있다. 등산로는 N개의 작은 오두막들이 N −1개의 오솔길로 이어진 형태이다. 한 오솔길은 두 개의 오두막을 양 방향으로 연결한다. 한 오솔길의 길이는 1이다. 어떤 오두막에서도 다른 모든 오두막으로 하나 이상의 오솔길을 따라 이동하는 것이 가능하다. 오두막들은 1번부터 N번까지 번호가 붙어 있으며, 1번 오두막이 산 정상에 있다. 1번 오두막에서 다른 오두막으로 가는 가장 짧은 길을 따라 가면서 거치는 모든 오솔길들은 항상 산을 내려가는 방향이다.</p>

<p>철수는 등산 마니아이다. 철수가 한 오두막에서 다른 오두막으로 갈 때는 항상 <strong>산 정상을 거치는 가장 짧은 길</strong>을 따라 간다. 이렇게 간 길의 다양성은 길에 포함된 오솔길의 개수로 정의된다. 두 번 이상 지나간 오솔길은 <strong>한 번만</strong> 센다는 것에 주의하라.</p>

<p>아래 그림은 가능한 하나의 상황을 보여 준다. 산 정상에 1번 오두막이 있고 3번 오두막과 4번 오두막이 오솔길로 이어져 있다.</p>

<p style="text-align: center;"><img alt="" src="https://upload.acmicpc.net/12b4c39d-c5cc-47ec-9bed-88696fa063ea/-/preview/" style="width: 338px; height: 253px;"></p>

<p>아래 그림은 2번 오두막에서 7번 오두막으로 가는 가장 짧은 길을 보여준다.</p>

<p style="text-align: center;"><img alt="" src="https://upload.acmicpc.net/eeb25e07-2313-4eeb-8b94-7395d7724d0b/-/preview/" style="width: 355px; height: 232px;"></p>

<p>아래 그림은 2번 오두막에서 7번 오두막으로, 정상을 거쳐서 가는 가장 짧은 길을 보여 준다.</p>

<p style="text-align: center;"><img alt="" src="https://upload.acmicpc.net/28038a0d-0133-4bd3-94c9-c179e917ff1f/-/preview/" style="width: 362px; height: 232px;"></p>

<p>등산로의 구성을 입력으로 받아 모든 가능한 i, j의 쌍에 대해서(1 ≤ i &lt; j ≤ N), 철수가 i번 오두막에서 j번 오두막으로 가는 길의 다양성의 총 합을 계산하는 프로그램을 작성하라.</p>

### 입력 

 <p>첫 번째 줄에 N이 주어진다. 다음 N −1개의 줄에 오두막 번호 두 개가 공백 하나를 사이에 두고 주어진다. 두 오두막이 오솔길로 이어져 있다는 뜻이다.</p>

### 출력 

 <p>첫 번째 줄에 문제의 정답을 출력한다.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>8</td><td class="subtask-body"><p>1번 오두막과 2번 오두막, 2번 오두막과 3번 오두막, · · ·, 과 같이 모든 i (1 ≤ i ≤ N − 1)에 대해 i번 오두막이 i + 1번 오두막과 오솔길로 이어짐.</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>11</td><td class="subtask-body"><p>1번 오두막과 다른 모든 오두막이 각각 오솔길로 이어짐.</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>19</td><td class="subtask-body"><p>1번 오두막에서 산을 내려가는 방향으로 갈 때, (1번 포함) 모든 오두막에서 내려가는 방향의 오솔길은 2개이거나 0개이다. 또, 내려가는 방향의 오솔길이 0개인 모든 오두막은 1번 오두막에서의 거리가 동일하다.</p>
</td></tr><tr data-subtask-id="4"><td>4</td><td>17</td><td class="subtask-body"><p>N ≤ 100</p>
</td></tr><tr data-subtask-id="5"><td>5</td><td>14</td><td class="subtask-body"><p>N ≤ 5 000</p>
</td></tr><tr data-subtask-id="6"><td>6</td><td>31</td><td class="subtask-body"><p>추가 제약 조건 없음</p>
</td></tr></tbody></table></div>

