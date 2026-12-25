---
hide: [toc]
wikidocs: false
---
# 레이아웃 실험실

07장에서 배운 정렬과 Modifier를 눌러서 바꿔 보는 곳이에요. 결과와 Kotlin 코드가 함께 바뀝니다. 브라우저로 흉내 낸 것이라 글자 모양은 실제 휴대폰과 조금 달라요.

## Column과 Row 정렬

<div class="lab" id="lab-align"><p>이 실험은 자바스크립트가 켜져 있어야 보여요.</p></div>

이렇게 해 보세요.

1. `Column` 에서 세로 가운데, 가로 가운데로 맞춰 보세요. 로그인 화면에서 가장 많이 쓰는 배치예요.
2. 그대로 `Row` 로 바꿔 보세요. 어느 쪽이 `Arrangement` 로, 어느 쪽이 `Alignment` 로 바뀌었나요?
3. `SpaceBetween` 과 `SpaceEvenly` 는 양 끝 여백이 어떻게 다른가요?

## Modifier 순서

위에서 아래로 한 겹씩 적용돼요. 화살표로 순서를 바꾸면 결과가 어떻게 달라지는지 보세요.

<div class="lab" id="lab-mod"><p>이 실험은 자바스크립트가 켜져 있어야 보여요.</p></div>

이렇게 해 보세요.

1. `padding` 을 `background` 위로 올려 보세요. 여백이 배경 안에 있나요, 밖에 있나요?
2. `clip` 을 더해 `background` 위에 두었다가, 다시 `background` 아래로 내려 보세요. 왜 모서리가 다시 각질까요?
3. `size` 를 두 개 넣으면 어느 쪽이 이길까요? 넣기 전에 먼저 맞혀 보세요.

👉 이어서 [08. [실습 1] 상태와 카운터 앱](08-counter.md)

<script src="../javascripts/playground.js"></script>
