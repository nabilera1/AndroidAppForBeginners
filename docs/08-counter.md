# 08. [실습 1] 상태와 카운터 앱

<div class="goal-box" markdown>
**이번 장 목표**

- 상태(State)가 무엇이고 왜 필요한지 이해한다.
- `remember`, `mutableIntStateOf`, `rememberSaveable` 을 쓴다.
- 버튼을 누르면 숫자가 바뀌는 카운터 앱을 완성한다.
</div>

## 완성 화면

![카운터 완성 화면](images/phone-counter.svg)

## 왜 그냥 변수로는 안 될까?

```kotlin title="❌ 동작하지 않는 코드"
@Composable
fun BrokenCounter() {
    var count = 0
    Button(onClick = { count++ }) {
        Text("눌린 횟수: $count")   // 아무리 눌러도 0
    }
}
```

`count` 값은 바뀌지만, **Compose는 그 사실을 몰라서** 화면을 다시 그리지 않아요. Compose에게 "이 값이 바뀌면 알려 줘!"라고 말하려면 **상태(State)** 로 만들어야 해요.

## 상태가 화면을 움직이는 원리

![상태 순환](images/state-cycle.svg)

```kotlin
var count by remember { mutableIntStateOf(0) }
```

| 부분 | 뜻 |
|---|---|
| `mutableIntStateOf(0)` | Compose가 지켜보는 **정수 상태**, 처음 값은 0 |
| `remember { }` | 화면을 다시 그려도(재구성) 값을 **잊지 않고 기억** |
| `by` | `count.value` 대신 `count` 로 편하게 쓰게 해 줌 |

!!! info "재구성(Recomposition)"
    상태가 바뀌면 Compose는 그 상태를 읽는 Composable 함수를 **다시 실행**해서 화면을 새로 그려요. 이걸 재구성이라고 해요. 우리는 화면을 직접 고치지 않고 **상태만 바꾸면 돼요.**

## 따라 만들기

### 1단계: 새 프로젝트

**Empty Activity** 로 `Counter` 프로젝트를 만드세요. (03장 참고)

### 2단계: 화면 뼈대

`MainActivity.kt` 의 `Greeting` 함수와 `GreetingPreview` 를 지우고, 아래 함수를 추가해요.

```kotlin
@Composable
fun CounterScreen(modifier: Modifier = Modifier) {
    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Text(text = "0", fontSize = 96.sp, fontWeight = FontWeight.Bold)
        Text(text = "번 눌렀어요")
    }
}
```

### 3단계: 상태 추가와 버튼

```kotlin hl_lines="3 12 13 14 15 16 17"
@Composable
fun CounterScreen(modifier: Modifier = Modifier) {
    var count by rememberSaveable { mutableIntStateOf(0) }

    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Text(text = "$count", fontSize = 96.sp, fontWeight = FontWeight.Bold)
        Text(text = "번 눌렀어요")
        Row(horizontalArrangement = Arrangement.spacedBy(16.dp)) {
            FilledTonalButton(onClick = { if (count > 0) count-- }) { Text("-1") }
            Button(onClick = { count++ }) { Text("+1") }
        }
        OutlinedButton(onClick = { count = 0 }) { Text("초기화") }
    }
}
```

!!! tip "remember vs rememberSaveable"
    에뮬레이터를 **가로로 돌려** 보세요. `remember` 는 화면이 회전하면 값이 0으로 돌아가지만, `rememberSaveable` 은 값을 지켜 줘요. 사용자 입력처럼 잃으면 안 되는 값에는 `rememberSaveable` 을 쓰세요.

### 4단계: setContent 에 연결

```kotlin
setContent {
    CounterTheme {
        Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
            CounterScreen(modifier = Modifier.padding(innerPadding))
        }
    }
}
```

## 전체 코드

??? example "MainActivity.kt 전체 (펼쳐 보기)"

    ```kotlin
    package com.example.counter

    import android.os.Bundle
    import androidx.activity.ComponentActivity
    import androidx.activity.compose.setContent
    import androidx.activity.enableEdgeToEdge
    import androidx.compose.foundation.layout.*
    import androidx.compose.material3.*
    import androidx.compose.runtime.*
    import androidx.compose.runtime.saveable.rememberSaveable
    import androidx.compose.ui.Alignment
    import androidx.compose.ui.Modifier
    import androidx.compose.ui.text.font.FontWeight
    import androidx.compose.ui.tooling.preview.Preview
    import androidx.compose.ui.unit.dp
    import androidx.compose.ui.unit.sp
    import com.example.counter.ui.theme.CounterTheme

    class MainActivity : ComponentActivity() {
        override fun onCreate(savedInstanceState: Bundle?) {
            super.onCreate(savedInstanceState)
            enableEdgeToEdge()
            setContent {
                CounterTheme {
                    Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                        CounterScreen(modifier = Modifier.padding(innerPadding))
                    }
                }
            }
        }
    }

    @Composable
    fun CounterScreen(modifier: Modifier = Modifier) {
        var count by rememberSaveable { mutableIntStateOf(0) }

        Column(
            modifier = modifier.fillMaxSize(),
            verticalArrangement = Arrangement.spacedBy(16.dp, Alignment.CenterVertically),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            Text(
                text = "$count",
                fontSize = 96.sp,
                fontWeight = FontWeight.Bold,
                color = MaterialTheme.colorScheme.primary
            )
            Text(text = "번 눌렀어요", style = MaterialTheme.typography.titleMedium)
            Row(horizontalArrangement = Arrangement.spacedBy(16.dp)) {
                FilledTonalButton(onClick = { if (count > 0) count-- }) { Text("-1") }
                Button(onClick = { count++ }) { Text("+1") }
            }
            OutlinedButton(onClick = { count = 0 }) { Text("초기화") }
        }
    }

    @Preview(showBackground = true)
    @Composable
    fun CounterPreview() {
        CounterTheme { CounterScreen() }
    }
    ```

[이 장의 코드 내려받기 (zip)](downloads/08-counter.zip){ .md-button }

!!! note "import 를 `*` 로 줄였어요"
    교재에서는 짧게 보이려고 `androidx.compose.foundation.layout.*` 처럼 썼어요. 직접 칠 때는 빨간 글자에 ++alt+enter++ 로 하나씩 import 해도 똑같이 동작해요.

## 실전 팁: 상태 끌어올리기 (State Hoisting)

실전에서는 상태를 **화면 블록 밖으로 꺼내** 전달하는 방식을 많이 써요. 그러면 같은 블록을 여러 곳에서 재사용하고, 테스트하기도 쉬워져요.

```kotlin
@Composable
fun CounterDisplay(count: Int, onIncrease: () -> Unit) {   // 상태를 받기만 함
    Button(onClick = onIncrease) { Text("눌린 횟수: $count") }
}

@Composable
fun CounterScreen() {
    var count by rememberSaveable { mutableIntStateOf(0) }  // 상태는 여기서 관리
    CounterDisplay(count = count, onIncrease = { count++ })
}
```

**"상태는 위에서 아래로, 이벤트는 아래에서 위로"** 이 원칙은 13장 ViewModel에서 다시 만나요.

## 도전 과제

1. 숫자가 10 이상이면 글자색을 빨간색으로 바꿔 보세요. (힌트: `color = if (count >= 10) Color.Red else ...`)
2. `+5` 버튼을 추가해 보세요.
3. 숫자를 **직접 눌러도** 1씩 올라가게 해 보세요. (힌트: `Modifier.clickable`)

## 확인 문제

1. 상태가 바뀔 때 Compose가 화면을 다시 그리는 것을 무엇이라고 할까요?
2. 화면을 회전해도 값을 지키려면 `remember` 대신 무엇을 쓸까요?

??? success "정답 보기"
    1. 재구성(Recomposition)
    2. `rememberSaveable`

👉 [09. [실습 2] 나의 명함 앱](09-business-card.md)
