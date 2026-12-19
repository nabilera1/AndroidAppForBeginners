> 🎯 **이번 장 목표**
>
> - `@Composable` 함수가 무엇인지 이해한다.
> - `Text`, `Button`, `Image`, `Icon` 같은 기본 블록을 쓴다.
> - `@Preview` 로 여러 모양을 미리 본다.

## Composable = 화면 레고 블록

![Compose 트리](https://raw.githubusercontent.com/nabilera1/AndroidAppForBeginners/main/docs/images/png/compose-tree.png)

- `@Composable` 이 붙은 함수는 **화면의 한 조각**을 그립니다.
- Composable 안에서 다른 Composable을 부르면 **상자 안에 상자**가 들어가요.
- 이름은 **대문자로 시작**하는 게 약속이에요. (`ProfileScreen`, `Greeting`)
- 값을 돌려주지(`return`) 않고 **화면에 그리기만** 해요.

## 기본 블록 모음

📄 `기본 블록 연습`

```kotlin
@Composable
fun BasicBlocks() {
    Column(modifier = Modifier.padding(16.dp)) {
        Text(
            text = "큰 제목",
            fontSize = 28.sp,
            fontWeight = FontWeight.Bold,
            color = MaterialTheme.colorScheme.primary
        )
        Text(text = "작은 설명 글", style = MaterialTheme.typography.bodyMedium)

        Spacer(modifier = Modifier.height(16.dp))   // 빈 공간

        Button(onClick = { /* 눌렀을 때 할 일 */ }) {
            Text("기본 버튼")
        }
        OutlinedButton(onClick = { }) { Text("테두리 버튼") }
        TextButton(onClick = { }) { Text("글자 버튼") }

        Image(
            painter = painterResource(id = R.drawable.ic_launcher_foreground),
            contentDescription = "앱 로고",            // 화면 낭독기가 읽어 줄 설명
            modifier = Modifier.size(96.dp)
        )
    }
}
```

| 블록 | 쓰임 | 자주 쓰는 속성 |
|---|---|---|
| `Text` | 글자 | `text`, `fontSize`, `fontWeight`, `color`, `style` |
| `Button` 류 | 누를 수 있는 버튼 | `onClick`, `enabled` |
| `Image` | 그림 | `painter`, `contentDescription`, `contentScale` |
| `Spacer` | 빈 공간 | `Modifier.height()`, `.width()` |
| `Card` | 그림자 있는 카드 | `modifier`, `colors` |
| `TextField` | 글자 입력 | `value`, `onValueChange`, `label` (10장) |

> ℹ️ **dp와 sp**
>
> - **dp**: 크기·간격 단위. 화면 해상도가 달라도 눈에 보이는 크기가 비슷해요.
> - **sp**: 글자 크기 단위. 사용자가 휴대폰 설정에서 글자를 크게 하면 함께 커져요. **글자에는 꼭 sp!**


## 그림 넣는 법

1. 그림 파일(png, jpg, webp) 이름을 **영어 소문자, 숫자, 밑줄**로 바꿔요. 예: `my_photo.png`
2. Project 창의 `res/drawable` 폴더에 끌어다 놓아요.
3. 코드에서 `painterResource(R.drawable.my_photo)` 로 불러요.

> 💡 **아이콘은 Vector Asset으로**
>
> `res` 폴더 우클릭 ▸ **New ▸ Vector Asset** ▸ *Clip art* 를 누르면 구글 머티리얼 아이콘 수천 개 중에서 골라 `drawable`에 넣을 수 있어요. 사용법은 그림과 같아요: `Icon(painterResource(R.drawable.ic_call), contentDescription = "전화")`


## 미리보기 여러 개 만들기

```kotlin
@Preview(name = "라이트", showBackground = true)
@Preview(name = "다크", uiMode = Configuration.UI_MODE_NIGHT_YES, showBackground = true)
@Preview(name = "큰 글씨", fontScale = 1.5f, showBackground = true)
@Composable
fun BasicBlocksPreview() {
    MyFirstAppTheme { BasicBlocks() }
}
```

한 번에 세 가지 상황을 미리 볼 수 있어요. 실전에서는 **다크 모드와 큰 글씨** 확인이 아주 중요해요.

## Composable 함수에 값 전달하기

같은 블록을 재료만 바꿔 여러 번 쓰는 것이 Compose의 힘이에요.

```kotlin
@Composable
fun Badge(label: String, color: Color) {
    Text(
        text = label,
        color = Color.White,
        modifier = Modifier
            .background(color, shape = RoundedCornerShape(50))
            .padding(horizontal = 12.dp, vertical = 4.dp)
    )
}

@Composable
fun BadgeRow() {
    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
        Badge("Kotlin", Color(0xFF7F52FF))
        Badge("Compose", Color(0xFF4285F4))
        Badge("Android", Color(0xFF3DDC84))
    }
}
```

> ✅ **실전 팁: 작게 쪼개세요**
>
> 한 함수가 화면 전체를 그리면 읽기 어려워요. `Header()`, `ProfileCard()`, `ContactRow()` 처럼 **작은 Composable로 쪼개고** 조립하는 습관을 들이세요. 다음 장부터 계속 이렇게 만들어요.


## 도전 과제

1. `Badge` 에 `"초보"`, `"성장중"` 배지를 더 추가해 보세요.
2. `BasicBlocks` 의 버튼 하나를 `enabled = false` 로 만들어 회색이 되는지 확인하세요.

## 확인 문제

1. 글자 크기에 써야 하는 단위는 dp일까요 sp일까요?
2. `res/drawable` 에 넣을 수 없는 파일 이름은? ① `cat.png` ② `My Cat.png` ③ `cat_2.png`

> ✅ **정답 보기**
>
> 1. sp
> 2. ② (대문자와 띄어쓰기는 안 돼요)


👉 [07. 레이아웃과 Modifier](https://wikidocs.net/519902)
