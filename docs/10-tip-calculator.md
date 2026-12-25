# 10. [실습 3] 팁 계산기

<div class="goal-box" markdown>
**이번 장 목표**

- `TextField` 로 사용자 입력을 받는다.
- 글자를 숫자로 안전하게 바꾸고 계산한다.
- `Switch` 로 옵션을 켜고 끈다.
- 계산 로직을 함수로 분리해 테스트하기 쉽게 만든다.
</div>

!!! note "실전 연결"
    이 장의 **입력 → 검증 → 계산 → 표시** 흐름은 회원가입, 로그인, 가계부, 단위 변환기 등 모든 **입력 폼**의 기본이에요.

## 완성 화면과 데이터 흐름

![팁 계산기 흐름](images/tip-flow.svg)

## TextField 이해하기

```kotlin
var amountInput by remember { mutableStateOf("") }

TextField(
    value = amountInput,                       // ① 지금 보여 줄 글자 (상태)
    onValueChange = { amountInput = it },      // ② 사용자가 글자를 바꾸면 상태 갱신
    label = { Text("식사 금액") }
)
```

TextField는 스스로 글자를 기억하지 않아요. **우리가 가진 상태를 보여 주고, 바뀌면 알려 줄 뿐**이에요. 그래서 `value` 와 `onValueChange` 를 항상 짝으로 써요.

## 따라 만들기

### 1단계: 계산 함수 (화면과 분리!)

```kotlin
fun calculateTip(amount: Double, tipPercent: Double = 15.0, roundUp: Boolean): String {
    var tip = tipPercent / 100 * amount
    if (roundUp) {
        tip = kotlin.math.ceil(tip / 100) * 100      // 100원 단위 올림
    }
    return NumberFormat.getCurrencyInstance(Locale.KOREA).format(tip)
}
```

!!! success "실전 팁: 계산은 화면 밖으로"
    계산 로직을 Composable 밖의 일반 함수로 빼 두면 **화면 없이도 테스트**할 수 있어요. (도전 과제 3 참고)

### 2단계: 재사용할 숫자 입력칸

```kotlin
@Composable
fun NumberField(
    label: String,
    value: String,
    onValueChange: (String) -> Unit,
    imeAction: ImeAction,
    modifier: Modifier = Modifier
) {
    OutlinedTextField(
        value = value,
        onValueChange = onValueChange,
        label = { Text(label) },
        singleLine = true,
        keyboardOptions = KeyboardOptions(
            keyboardType = KeyboardType.Number,   // 숫자 키패드
            imeAction = imeAction                  // 키보드의 '다음'/'완료' 버튼
        ),
        modifier = modifier.fillMaxWidth()
    )
}
```

### 3단계: 화면 조립

```kotlin
@Composable
fun TipCalculatorScreen(modifier: Modifier = Modifier) {
    var amountInput by rememberSaveable { mutableStateOf("") }
    var tipInput by rememberSaveable { mutableStateOf("15") }
    var roundUp by rememberSaveable { mutableStateOf(false) }

    val amount = amountInput.toDoubleOrNull() ?: 0.0     // 잘못된 입력은 0으로
    val tipPercent = tipInput.toDoubleOrNull() ?: 0.0
    val tip = calculateTip(amount, tipPercent, roundUp)

    Column(
        modifier = modifier
            .padding(24.dp)
            .verticalScroll(rememberScrollState()),      // 작은 화면에서 스크롤
        verticalArrangement = Arrangement.spacedBy(16.dp)
    ) {
        Text("팁 계산기", style = MaterialTheme.typography.headlineMedium)
        NumberField("식사 금액", amountInput, { amountInput = it }, ImeAction.Next)
        NumberField("팁 비율 (%)", tipInput, { tipInput = it }, ImeAction.Done)
        Row(verticalAlignment = Alignment.CenterVertically) {
            Text("100원 단위로 올림", modifier = Modifier.weight(1f))
            Switch(checked = roundUp, onCheckedChange = { roundUp = it })
        }
        Card(modifier = Modifier.fillMaxWidth()) {
            Column(Modifier.padding(24.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                Text("팁 금액", style = MaterialTheme.typography.titleMedium)
                Text(tip, style = MaterialTheme.typography.displaySmall, color = MaterialTheme.colorScheme.primary)
            }
        }
    }
}
```

`amount` 와 `tip` 은 상태가 아니라 **상태로부터 계산된 값**이에요. 상태(`amountInput`)가 바뀌면 재구성되면서 자동으로 다시 계산돼요. 상태는 꼭 필요한 것만 두는 게 좋아요.

## 전체 코드

??? example "MainActivity.kt 전체"

    ```kotlin
    package com.example.tipcalculator

    import android.os.Bundle
    import androidx.activity.ComponentActivity
    import androidx.activity.compose.setContent
    import androidx.activity.enableEdgeToEdge
    import androidx.compose.foundation.layout.*
    import androidx.compose.foundation.rememberScrollState
    import androidx.compose.foundation.text.KeyboardOptions
    import androidx.compose.foundation.verticalScroll
    import androidx.compose.material3.*
    import androidx.compose.runtime.*
    import androidx.compose.runtime.saveable.rememberSaveable
    import androidx.compose.ui.Alignment
    import androidx.compose.ui.Modifier
    import androidx.compose.ui.text.input.ImeAction
    import androidx.compose.ui.text.input.KeyboardType
    import androidx.compose.ui.tooling.preview.Preview
    import androidx.compose.ui.unit.dp
    import com.example.tipcalculator.ui.theme.TipCalculatorTheme
    import java.text.NumberFormat
    import java.util.Locale
    import kotlin.math.ceil

    class MainActivity : ComponentActivity() {
        override fun onCreate(savedInstanceState: Bundle?) {
            super.onCreate(savedInstanceState)
            enableEdgeToEdge()
            setContent {
                TipCalculatorTheme {
                    Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                        TipCalculatorScreen(Modifier.padding(innerPadding))
                    }
                }
            }
        }
    }

    @Composable
    fun TipCalculatorScreen(modifier: Modifier = Modifier) {
        var amountInput by rememberSaveable { mutableStateOf("") }
        var tipInput by rememberSaveable { mutableStateOf("15") }
        var roundUp by rememberSaveable { mutableStateOf(false) }

        val amount = amountInput.toDoubleOrNull() ?: 0.0
        val tipPercent = tipInput.toDoubleOrNull() ?: 0.0
        val tip = calculateTip(amount, tipPercent, roundUp)

        Column(
            modifier = modifier
                .padding(24.dp)
                .verticalScroll(rememberScrollState()),
            verticalArrangement = Arrangement.spacedBy(16.dp)
        ) {
            Text("팁 계산기", style = MaterialTheme.typography.headlineMedium)
            NumberField("식사 금액", amountInput, { amountInput = it }, ImeAction.Next)
            NumberField("팁 비율 (%)", tipInput, { tipInput = it }, ImeAction.Done)
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text("100원 단위로 올림", modifier = Modifier.weight(1f))
                Switch(checked = roundUp, onCheckedChange = { roundUp = it })
            }
            Card(modifier = Modifier.fillMaxWidth()) {
                Column(
                    Modifier
                        .fillMaxWidth()
                        .padding(24.dp),
                    horizontalAlignment = Alignment.CenterHorizontally
                ) {
                    Text("팁 금액", style = MaterialTheme.typography.titleMedium)
                    Text(
                        tip,
                        style = MaterialTheme.typography.displaySmall,
                        color = MaterialTheme.colorScheme.primary
                    )
                }
            }
        }
    }

    @Composable
    fun NumberField(
        label: String,
        value: String,
        onValueChange: (String) -> Unit,
        imeAction: ImeAction,
        modifier: Modifier = Modifier
    ) {
        OutlinedTextField(
            value = value,
            onValueChange = onValueChange,
            label = { Text(label) },
            singleLine = true,
            keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number, imeAction = imeAction),
            modifier = modifier.fillMaxWidth()
        )
    }

    fun calculateTip(amount: Double, tipPercent: Double = 15.0, roundUp: Boolean): String {
        var tip = tipPercent / 100 * amount
        if (roundUp) tip = ceil(tip / 100) * 100
        return NumberFormat.getCurrencyInstance(Locale.KOREA).format(tip)
    }

    @Preview(showBackground = true)
    @Composable
    fun TipPreview() {
        TipCalculatorTheme { TipCalculatorScreen() }
    }
    ```

[이 장의 코드 내려받기 (zip)](downloads/10-tip-calculator.zip){ .md-button }

## 실전 팁: 입력 오류 알려 주기

```kotlin
val isError = amountInput.isNotEmpty() && amountInput.toDoubleOrNull() == null
OutlinedTextField(
    ...,
    isError = isError,
    supportingText = { if (isError) Text("숫자만 입력해 주세요") }
)
```

회원가입 화면의 "비밀번호는 8자 이상" 같은 안내가 바로 이 방식이에요.

## 도전 과제

1. 인원 수 입력칸을 추가해서 **1인당 낼 금액**을 보여 주세요.
2. 위의 입력 오류 표시를 넣어 보세요.
3. (심화) `app/src/test/.../ExampleUnitTest.kt` 에 계산 함수 테스트를 써 보세요.
    ```kotlin
    @Test
    fun tip_15percent() {
        val expected = NumberFormat.getCurrencyInstance(Locale.KOREA).format(1500.0)
        assertEquals(expected, calculateTip(10000.0, 15.0, false))
    }
    ```
    파일 왼쪽의 ▶ 를 눌러 실행하면 초록색 ✔ 가 떠요.

## 확인 문제

1. `TextField` 에 항상 짝으로 써야 하는 두 매개변수는?
2. `"abc".toDoubleOrNull() ?: 0.0` 의 결과는?

??? success "정답 보기"
    1. `value` 와 `onValueChange`
    2. `0.0`

👉 [11. [실습 4] 여행지 목록 앱](11-list.md)
