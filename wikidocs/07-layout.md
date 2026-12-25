> 🎯 **이번 장 목표**
>
> - `Column`, `Row`, `Box` 로 화면을 배치한다.
> - 정렬(`Alignment`)과 간격(`Arrangement`)을 다룬다.
> - `Modifier` 로 크기·여백·배경·클릭을 꾸미고, 순서가 중요한 이유를 안다.

## 레이아웃 3총사

![레이아웃 3총사](https://raw.githubusercontent.com/nabilera1/AndroidAppForBeginners/main/docs/images/png/layouts.png)

```kotlin
Column {            // 세로로 쌓기
    Text("A"); Text("B"); Text("C")
}
Row {               // 가로로 나열
    Text("A"); Text("B"); Text("C")
}
Box {               // 겹쳐 쌓기 (나중에 쓴 것이 위로)
    Image(...)      // 배경
    Text("사진 위 글자", modifier = Modifier.align(Alignment.BottomCenter))
}
```

## 정렬과 간격

**▶ Column**


```kotlin
Column(
    modifier = Modifier.fillMaxSize(),
    verticalArrangement = Arrangement.Center,          // 세로: 가운데 모으기
    horizontalAlignment = Alignment.CenterHorizontally // 가로: 가운데 정렬
) { ... }
```


**▶ Row**


```kotlin
Row(
    modifier = Modifier.fillMaxWidth(),
    horizontalArrangement = Arrangement.SpaceBetween,  // 가로: 양 끝으로 벌리기
    verticalAlignment = Alignment.CenterVertically      // 세로: 가운데 정렬
) { ... }
```


| `Arrangement` 값 | 모양 (● = 아이템) |
|---|---|
| `Start` / `Top` | `●●●______` |
| `Center` | `___●●●___` |
| `End` / `Bottom` | `______●●●` |
| `SpaceBetween` | `●___●___●` |
| `SpaceEvenly` | `_●__●__●_` |
| `spacedBy(8.dp)` | 아이템 사이마다 8dp |

> 💡 **외우는 법**
>
> **쌓는 방향**(Column의 세로, Row의 가로)은 **Arrangement**, **그 반대 방향**은 **Alignment** 예요.


## Modifier: 만능 꾸미개

```kotlin
Text(
    text = "카드",
    modifier = Modifier
        .fillMaxWidth()                 // 가로로 꽉 채우기
        .padding(16.dp)                 // 바깥 여백
        .clip(RoundedCornerShape(12.dp))// 모서리 둥글게
        .background(Color(0xFFE6F9EE))  // 배경색
        .clickable { /* 클릭 */ }        // 누를 수 있게
        .padding(24.dp)                 // 안쪽 여백
)
```

| Modifier | 하는 일 |
|---|---|
| `fillMaxSize()` / `fillMaxWidth()` | 부모 크기만큼 채우기 |
| `size(48.dp)` / `height()` / `width()` | 크기 지정 |
| `padding(16.dp)` | 여백 |
| `background(color, shape)` | 배경 |
| `border(2.dp, color, shape)` | 테두리 |
| `clip(CircleShape)` | 모양대로 자르기 (동그란 프로필 사진!) |
| `clickable { }` | 클릭 가능 |
| `weight(1f)` | Row/Column 안에서 남은 공간 나눠 갖기 |

### 순서가 결과를 바꿔요

![Modifier 순서](https://raw.githubusercontent.com/nabilera1/AndroidAppForBeginners/main/docs/images/png/modifier-order.png)

Modifier는 **위에서 아래로 한 겹씩** 적용돼요. 그래서 위 코드처럼 `padding → background → padding` 을 쓰면 "바깥 여백 + 배경 + 안쪽 여백"을 한 번에 만들 수 있어요.

### weight: 남은 공간 나누기

```kotlin
Row(Modifier.fillMaxWidth()) {
    Text("이름", Modifier.weight(1f))           // 1/3
    Text("홍길동 님 반갑습니다", Modifier.weight(2f)) // 2/3
}
```

검색창(넓게) + 검색 버튼(좁게) 같은 실전 화면에서 정말 자주 써요.

> 💡 **눈으로 확인하기**
>
> [레이아웃 실험실](https://nabilera1.github.io/AndroidAppForBeginners/playground/)에서는 정렬과 Modifier 순서를 눌러서 바꾸며 결과와 코드를 함께 볼 수 있어요. 설치 없이 브라우저에서 됩니다.


## 실습: 프로필 한 줄 만들기

메신저 친구 목록에서 흔히 보는 한 줄을 만들어 봐요.

```kotlin
@Composable
fun FriendRow(name: String, message: String) {
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .padding(horizontal = 16.dp, vertical = 8.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        Box(
            modifier = Modifier
                .size(48.dp)
                .clip(CircleShape)
                .background(MaterialTheme.colorScheme.primaryContainer),
            contentAlignment = Alignment.Center
        ) {
            Text(name.take(1), fontWeight = FontWeight.Bold)   // 이름 첫 글자
        }
        Spacer(Modifier.width(12.dp))
        Column(Modifier.weight(1f)) {
            Text(name, fontWeight = FontWeight.Bold)
            Text(message, color = Color.Gray, maxLines = 1, overflow = TextOverflow.Ellipsis)
        }
        Text("오후 3:12", fontSize = 12.sp, color = Color.Gray)
    }
}

@Preview(showBackground = true)
@Composable
fun FriendRowPreview() {
    Column {
        FriendRow("김민지", "오늘 안드로이드 공부 같이 할래?")
        FriendRow("이철수", "카운터 앱 다 만들었어! 아주 긴 메시지는 말줄임표로 잘려요")
    }
}
```

> ✅ **실전 팁**
>
> `maxLines = 1` + `TextOverflow.Ellipsis` 는 긴 글을 `...` 으로 줄여 줘요. 목록 화면에서 필수!


## 확인 문제

1. 가로로 나열하고 양 끝으로 벌리려면 어떤 레이아웃과 어떤 Arrangement를 쓸까요?
2. 동그란 프로필 사진을 만들 때 쓰는 Modifier는?

> ✅ **정답 보기**
>
> 1. `Row` + `Arrangement.SpaceBetween`
> 2. `Modifier.clip(CircleShape)`


👉 [08. [실습 1] 상태와 카운터 앱](https://wikidocs.net/519903)
