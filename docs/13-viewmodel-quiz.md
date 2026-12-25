# 13. [실습 6] ViewModel로 만드는 퀴즈 앱

<div class="goal-box" markdown>
**이번 장 목표**

- ViewModel이 필요한 이유를 이해한다.
- `StateFlow` 로 화면 상태(UI State)를 한 곳에서 관리한다.
- 단방향 데이터 흐름(상태는 아래로, 이벤트는 위로)으로 퀴즈 앱을 만든다.
</div>

## 완성 화면

![퀴즈 앱](images/phone-quiz.svg)

## 왜 ViewModel이 필요할까?

지금까지는 상태를 Composable 안에서 `remember` 로 관리했어요. 그런데 앱이 커지면 문제가 생겨요.

- 화면 코드에 **규칙(정답 확인, 점수 계산)** 까지 섞여 읽기 어려워져요.
- 화면이 회전하거나 다크 모드로 바뀌면 Activity가 다시 만들어지면서 값이 사라질 수 있어요.

**ViewModel** 은 화면이 다시 만들어져도 살아남는 **데이터 보관 상자**이자 **규칙 담당자**예요.

![ViewModel 구조](images/viewmodel.svg)

| 역할 | 담당 | 예시 |
|---|---|---|
| 그리기 | Composable (UI) | 문제 글자, 보기 버튼 |
| 데이터 · 규칙 | ViewModel | 현재 문제 번호, 점수, 정답 확인 |

## 따라 만들기

### 1단계: 라이브러리 추가

```toml title="gradle/libs.versions.toml"
[versions]
lifecycle = "2.11.1"

[libraries]
androidx-lifecycle-viewmodel-compose = { group = "androidx.lifecycle", name = "lifecycle-viewmodel-compose", version.ref = "lifecycle" }
androidx-lifecycle-runtime-compose = { group = "androidx.lifecycle", name = "lifecycle-runtime-compose", version.ref = "lifecycle" }
```

```kotlin title="app/build.gradle.kts"
implementation(libs.androidx.lifecycle.viewmodel.compose)
implementation(libs.androidx.lifecycle.runtime.compose)
```

### 2단계: 데이터 모델

```kotlin title="QuizModel.kt"
data class Question(
    val text: String,
    val options: List<String>,
    val answerIndex: Int
)

val capitalQuestions = listOf(
    Question("프랑스의 수도는?", listOf("런던", "파리", "로마", "베를린"), 1),
    Question("일본의 수도는?", listOf("오사카", "교토", "도쿄", "삿포로"), 2),
    Question("호주의 수도는?", listOf("시드니", "멜버른", "캔버라", "퍼스"), 2),
    Question("캐나다의 수도는?", listOf("오타와", "토론토", "밴쿠버", "몬트리올"), 0),
    Question("브라질의 수도는?", listOf("리우데자네이루", "상파울루", "브라질리아", "살바도르"), 2),
)

// 화면이 그리는 데 필요한 모든 값을 한 덩어리로
data class QuizUiState(
    val index: Int = 0,           // 지금 문제 번호 (0부터)
    val score: Int = 0,
    val selected: Int? = null,    // 고른 보기 (아직 안 골랐으면 null)
    val isFinished: Boolean = false
)
```

!!! info "UI State 한 덩어리"
    화면 상태를 `QuizUiState` 하나로 묶으면, 화면은 **이 한 객체만 보고** 그리면 돼요. 실무에서 가장 많이 쓰는 패턴이에요.

### 3단계: ViewModel

```kotlin title="QuizViewModel.kt"
class QuizViewModel : ViewModel() {

    val questions = capitalQuestions.shuffled()   // 매번 문제 순서 섞기

    private val _uiState = MutableStateFlow(QuizUiState())      // (1)!
    val uiState: StateFlow<QuizUiState> = _uiState.asStateFlow() // (2)!

    fun selectAnswer(optionIndex: Int) {
        val state = _uiState.value
        if (state.selected != null) return                       // 이미 골랐으면 무시
        val correct = optionIndex == questions[state.index].answerIndex
        _uiState.update {                                         // (3)!
            it.copy(selected = optionIndex, score = if (correct) it.score + 20 else it.score)
        }
    }

    fun next() {
        _uiState.update {
            if (it.index + 1 >= questions.size) it.copy(isFinished = true)
            else it.copy(index = it.index + 1, selected = null)
        }
    }

    fun restart() {
        _uiState.value = QuizUiState()
    }
}
```

1. `MutableStateFlow` 는 **값을 바꿀 수 있는** 흐름이에요. 밖에서 함부로 못 바꾸게 `private` 으로 숨겨요.
2. 밖(화면)에는 **읽기 전용** `StateFlow` 만 보여 줘요. 화면은 구독만 할 수 있어요.
3. `update { it.copy(...) }` 는 "지금 상태를 복사하되 일부만 바꿔서 새 상태로" 라는 뜻이에요. data class의 `copy` 가 여기서 빛나요!

### 4단계: 화면

```kotlin title="QuizScreen.kt"
@Composable
fun QuizScreen(
    modifier: Modifier = Modifier,
    viewModel: QuizViewModel = viewModel()          // ViewModel 받아오기
) {
    val state by viewModel.uiState.collectAsStateWithLifecycle()   // 상태 구독

    if (state.isFinished) {
        ResultView(score = state.score, onRestart = viewModel::restart, modifier = modifier)
        return
    }

    val question = viewModel.questions[state.index]
    Column(
        modifier = modifier.padding(24.dp).fillMaxSize(),
        verticalArrangement = Arrangement.spacedBy(12.dp)
    ) {
        Row {
            Text("문제 ${state.index + 1} / ${viewModel.questions.size}", Modifier.weight(1f))
            Text("점수 ${state.score}", color = MaterialTheme.colorScheme.primary, fontWeight = FontWeight.Bold)
        }
        LinearProgressIndicator(
            progress = { (state.index + 1f) / viewModel.questions.size },
            modifier = Modifier.fillMaxWidth()
        )
        Spacer(Modifier.height(24.dp))
        Text(question.text, style = MaterialTheme.typography.headlineSmall)
        Spacer(Modifier.height(12.dp))

        question.options.forEachIndexed { i, option ->
            val color = when {
                state.selected == null -> MaterialTheme.colorScheme.primary
                i == question.answerIndex -> Color(0xFF2E7D32)      // 정답은 초록
                i == state.selected -> MaterialTheme.colorScheme.error // 내가 고른 오답은 빨강
                else -> Color.Gray
            }
            OutlinedButton(
                onClick = { viewModel.selectAnswer(i) },              // 이벤트는 위로!
                modifier = Modifier.fillMaxWidth(),
                border = BorderStroke(2.dp, color)
            ) { Text(option, color = color) }
        }

        if (state.selected != null) {
            Button(onClick = viewModel::next, modifier = Modifier.align(Alignment.End)) {
                Text("다음 ▶")
            }
        }
    }
}

@Composable
fun ResultView(score: Int, onRestart: () -> Unit, modifier: Modifier = Modifier) {
    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Text(if (score >= 80) "🎉" else "💪", fontSize = 80.sp)
        Text("최종 점수: $score 점", style = MaterialTheme.typography.headlineMedium)
        Spacer(Modifier.height(16.dp))
        Button(onClick = onRestart) { Text("다시 하기") }
    }
}
```

`setContent` 에서는 `QuizScreen(Modifier.padding(innerPadding))` 를 부르면 끝!

### 5단계: 회전 테스트

에뮬레이터 옆 도구 막대의 **회전 버튼**을 눌러 보세요. 점수와 문제 번호가 **그대로** 유지되면 ViewModel이 제 역할을 하고 있는 거예요.

!!! warning "자주 하는 실수"
    - `QuizViewModel()` 처럼 **직접 생성하면 안 돼요.** 매번 새 상자가 만들어져서 값이 사라져요. 반드시 `viewModel()` 함수로 받아 오세요.
    - `collectAsStateWithLifecycle` 이 빨갛다면 `lifecycle-runtime-compose` 라이브러리를 추가했는지 확인하세요.

## 전체 코드

프로젝트 이름을 `Quiz` 로 만들었을 때의 코드예요. 이름이 다르면 맨 위 `package` 줄과 `QuizTheme` 을 내 프로젝트 것으로 바꾸세요.

??? example "QuizModel.kt 전체 (펼쳐 보기)"

    ```kotlin title="QuizModel.kt"
    package com.example.quiz

    data class Question(
        val text: String,
        val options: List<String>,
        val answerIndex: Int
    )

    val capitalQuestions = listOf(
        Question("프랑스의 수도는?", listOf("런던", "파리", "로마", "베를린"), 1),
        Question("일본의 수도는?", listOf("오사카", "교토", "도쿄", "삿포로"), 2),
        Question("호주의 수도는?", listOf("시드니", "멜버른", "캔버라", "퍼스"), 2),
        Question("캐나다의 수도는?", listOf("오타와", "토론토", "밴쿠버", "몬트리올"), 0),
        Question("브라질의 수도는?", listOf("리우데자네이루", "상파울루", "브라질리아", "살바도르"), 2),
    )

    // 화면이 그리는 데 필요한 모든 값을 한 덩어리로
    data class QuizUiState(
        val index: Int = 0,           // 지금 문제 번호 (0부터)
        val score: Int = 0,
        val selected: Int? = null,    // 고른 보기 (아직 안 골랐으면 null)
        val isFinished: Boolean = false
    )
    ```

??? example "QuizViewModel.kt 전체 (펼쳐 보기)"

    ```kotlin title="QuizViewModel.kt"
    package com.example.quiz

    import androidx.lifecycle.ViewModel
    import kotlinx.coroutines.flow.MutableStateFlow
    import kotlinx.coroutines.flow.StateFlow
    import kotlinx.coroutines.flow.asStateFlow
    import kotlinx.coroutines.flow.update

    class QuizViewModel : ViewModel() {

        val questions = capitalQuestions.shuffled()   // 매번 문제 순서 섞기

        private val _uiState = MutableStateFlow(QuizUiState())
        val uiState: StateFlow<QuizUiState> = _uiState.asStateFlow()

        fun selectAnswer(optionIndex: Int) {
            val state = _uiState.value
            if (state.selected != null) return                       // 이미 골랐으면 무시
            val correct = optionIndex == questions[state.index].answerIndex
            _uiState.update {
                it.copy(selected = optionIndex, score = if (correct) it.score + 20 else it.score)
            }
        }

        fun next() {
            _uiState.update {
                if (it.index + 1 >= questions.size) it.copy(isFinished = true)
                else it.copy(index = it.index + 1, selected = null)
            }
        }

        fun restart() {
            _uiState.value = QuizUiState()
        }
    }
    ```

??? example "QuizScreen.kt 전체 (펼쳐 보기)"

    ```kotlin title="QuizScreen.kt"
    package com.example.quiz

    import androidx.compose.foundation.BorderStroke
    import androidx.compose.foundation.layout.*
    import androidx.compose.material3.*
    import androidx.compose.runtime.Composable
    import androidx.compose.runtime.getValue
    import androidx.compose.ui.Alignment
    import androidx.compose.ui.Modifier
    import androidx.compose.ui.graphics.Color
    import androidx.compose.ui.text.font.FontWeight
    import androidx.compose.ui.unit.dp
    import androidx.compose.ui.unit.sp
    import androidx.lifecycle.compose.collectAsStateWithLifecycle
    import androidx.lifecycle.viewmodel.compose.viewModel

    @Composable
    fun QuizScreen(
        modifier: Modifier = Modifier,
        viewModel: QuizViewModel = viewModel()          // ViewModel 받아오기
    ) {
        val state by viewModel.uiState.collectAsStateWithLifecycle()   // 상태 구독

        if (state.isFinished) {
            ResultView(score = state.score, onRestart = viewModel::restart, modifier = modifier)
            return
        }

        val question = viewModel.questions[state.index]
        Column(
            modifier = modifier.padding(24.dp).fillMaxSize(),
            verticalArrangement = Arrangement.spacedBy(12.dp)
        ) {
            Row {
                Text("문제 ${state.index + 1} / ${viewModel.questions.size}", Modifier.weight(1f))
                Text("점수 ${state.score}", color = MaterialTheme.colorScheme.primary, fontWeight = FontWeight.Bold)
            }
            LinearProgressIndicator(
                progress = { (state.index + 1f) / viewModel.questions.size },
                modifier = Modifier.fillMaxWidth()
            )
            Spacer(Modifier.height(24.dp))
            Text(question.text, style = MaterialTheme.typography.headlineSmall)
            Spacer(Modifier.height(12.dp))

            question.options.forEachIndexed { i, option ->
                val color = when {
                    state.selected == null -> MaterialTheme.colorScheme.primary
                    i == question.answerIndex -> Color(0xFF2E7D32)      // 정답은 초록
                    i == state.selected -> MaterialTheme.colorScheme.error // 내가 고른 오답은 빨강
                    else -> Color.Gray
                }
                OutlinedButton(
                    onClick = { viewModel.selectAnswer(i) },              // 이벤트는 위로!
                    modifier = Modifier.fillMaxWidth(),
                    border = BorderStroke(2.dp, color)
                ) { Text(option, color = color) }
            }

            if (state.selected != null) {
                Button(onClick = viewModel::next, modifier = Modifier.align(Alignment.End)) {
                    Text("다음 ▶")
                }
            }
        }
    }

    @Composable
    fun ResultView(score: Int, onRestart: () -> Unit, modifier: Modifier = Modifier) {
        Column(
            modifier = modifier.fillMaxSize(),
            verticalArrangement = Arrangement.Center,
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            Text(if (score >= 80) "🎉" else "💪", fontSize = 80.sp)
            Text("최종 점수: $score 점", style = MaterialTheme.typography.headlineMedium)
            Spacer(Modifier.height(16.dp))
            Button(onClick = onRestart) { Text("다시 하기") }
        }
    }
    ```

??? example "MainActivity.kt 전체 (펼쳐 보기)"

    ```kotlin title="MainActivity.kt"
    package com.example.quiz

    import android.os.Bundle
    import androidx.activity.ComponentActivity
    import androidx.activity.compose.setContent
    import androidx.activity.enableEdgeToEdge
    import androidx.compose.foundation.layout.fillMaxSize
    import androidx.compose.foundation.layout.padding
    import androidx.compose.material3.Scaffold
    import androidx.compose.ui.Modifier
    import com.example.quiz.ui.theme.QuizTheme

    class MainActivity : ComponentActivity() {
        override fun onCreate(savedInstanceState: Bundle?) {
            super.onCreate(savedInstanceState)
            enableEdgeToEdge()
            setContent {
                QuizTheme {
                    Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                        QuizScreen(Modifier.padding(innerPadding))
                    }
                }
            }
        }
    }
    ```

[이 장의 코드 내려받기 (zip)](downloads/13-viewmodel-quiz.zip){ .md-button }

## 단방향 데이터 흐름 (UDF) 정리

```mermaid
flowchart LR
    VM["QuizViewModel<br/>uiState"] -- "상태 (문제, 점수)" --> UI["QuizScreen"]
    UI -- "이벤트 (selectAnswer, next)" --> VM
```

상태는 ViewModel에서 **아래로만**, 이벤트는 화면에서 **위로만** 흘러요. 데이터가 바뀌는 곳이 한 군데뿐이라 버그 찾기가 쉬워요.

## 도전 과제

1. 문제를 5개 더 추가하고, 결과 화면에 맞힌 개수를 보여 주세요.
2. 각 문제에 10초 타이머를 넣어 보세요. (힌트: ViewModel에서 `viewModelScope.launch { repeat(10) { delay(1000) ... } }`)
3. 퀴즈 주제를 "수도"에서 "영어 단어"로 바꿔 나만의 단어 퀴즈 앱을 만들어 보세요.

## 확인 문제

1. ViewModel 안에서 상태를 바꿀 수 있게 하고, 밖에는 읽기만 허용하려면 어떤 두 타입을 짝으로 쓸까요?
2. 화면에서 ViewModel을 얻는 올바른 방법은? ① `QuizViewModel()` ② `viewModel()`

??? success "정답 보기"
    1. `private val _uiState = MutableStateFlow(...)` + `val uiState: StateFlow = _uiState.asStateFlow()`
    2. ② `viewModel()`

👉 [14. [실습 7] Room으로 저장하는 할 일 앱](14-room-todo.md)
