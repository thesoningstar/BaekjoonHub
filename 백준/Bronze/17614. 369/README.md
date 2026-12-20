# [Bronze III] 369 - 17614 

[문제 링크](https://acmicpc.net/problem/17614) 

### 성능 요약

메모리: 2020 KB, 시간: 16 ms, 언어: C++20, 점수: 100점

### 분류

브루트포싱, 구현

### 제출 일자

2021년 05월 14일 14:35:09

### 문제 설명

<p>민수는 같은 반 친구들과 369게임을 하고 있다. 369게임은 여러 명이 원형으로 둘러 앉아 시작 위치의 사람이 1을 외치며 시작된다. 이후 시계방향으로 돌아가며 2, 3, 4와 같이 1씩 증가된 수가 자기 수가 된다. 순서대로 돌아오는 자기 수에 3, 6, 혹은 9가 포함되어 있지 않다면 그 수를 말해야 하며, 3, 6, 혹은 9가 포함되어 있으면 그 개수만큼 박수를 쳐야 한다. 이 규칙을 지키지 못하면 게임이 종료된다.</p>

<p>민수는 369게임이 N까지 규칙을 지키며 진행된다면 그때까지의 들은 박수의 횟수 가 총 몇 번인지 궁금했다. 예를 들어 N = 14라면, 3, 6, 9, 13에서 각각 한 번의 박 수를 치게 되므로 총 4회의 박수를 듣게 될 것이다. N = 36이라면 3, 6, 9, 13, 16. 19. 23. 26. 29. 30. 31. 32. 33. 34. 35, 36에서 박수를 치게 되는데 33, 36에서는 각 각 두 번 박수를 쳐야 하므로 총 18회가 된다. 1 이상의 정수 N에 대하여 369게임을 N까지 규칙을 지키며 진행된다면 그때까지 듣게 되는 박수의 총 횟수를 계산하여 출력하는 프로그램을 작성하시오.</p>

### 입력 

 <p>첫 번째 줄에 정수 N이 주어진다 (1 ≤ N ≤ 10<sup>6</sup>).</p>

### 출력 

 <p>박수의 총 횟수를 정수로 출력한다.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>4</td><td class="subtask-body"><p>N은 14 또는 36</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>5</td><td class="subtask-body"><p>1 ≤ N ≤ 10</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>11</td><td class="subtask-body"><p>1 ≤ N ≤ 100</p>
</td></tr><tr data-subtask-id="4"><td>4</td><td>38</td><td class="subtask-body"><p>1 ≤ N ≤ 10000</p>
</td></tr><tr data-subtask-id="5"><td>5</td><td>42</td><td class="subtask-body"><p>원래의 제약조건 이외에 아무 제약조건이 없다.</p>
</td></tr></tbody></table></div>

