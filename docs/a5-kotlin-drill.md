# 부록 E. Kotlin 연습 문제 14

<div class="goal-box" markdown>
**푸는 방법**

- 05장을 읽은 뒤에 풀어요. 설치 없이 **<https://play.kotlinlang.org>** 에서 바로 실행할 수 있어요.
- 문제마다 이 문법이 **앱의 어디에서 쓰이는지** 적어 두었어요. 그 장을 배우기 전에 풀면 코드가 훨씬 쉽게 읽힙니다.
</div>

!!! tip "막히면"
    풀이를 바로 펼치지 말고, [05장](05-kotlin-basics.md) 끝의 "한 장 요약" 표에서 필요한 문법을 먼저 찾아보세요. 풀이를 보았다면 창을 닫고 처음부터 다시 써 보세요.

## 1. 자기소개

이름과 태어난 해를 변수에 담고, 2026년에 몇 살이 되는지 계산해 `민지는 올해 17살이 됩니다` 라고 출력하세요.

쓰이는 곳: `Text("$name")`

??? success "풀이 보기"

    ```kotlin
    fun main() {
        val name = "민지"
        val birthYear = 2009
        println("${name}는 올해 ${2026 - birthYear}살이 됩니다")
    }
    ```

    실행 결과

    ```text
    민지는 올해 17살이 됩니다
    ```

## 2. 무료 배송

주문 금액이 30,000원 이상이면 배송비 0원, 아니면 3,000원을 돌려주는 `deliveryFee` 함수를 한 줄로 만드세요.

쓰이는 곳: 10장 계산기

??? success "풀이 보기"

    ```kotlin
    fun deliveryFee(price: Int) = if (price >= 30000) 0 else 3000

    fun main() {
        println(deliveryFee(29999))
        println(deliveryFee(30000))
    }
    ```

    실행 결과

    ```text
    3000
    0
    ```

## 3. 성적 등급

점수를 받아 90점 이상 A, 80점 이상 B, 70점 이상 C, 나머지는 D를 돌려주는 함수를 `when` 으로 만드세요. 0점보다 작거나 100점보다 크면 `잘못된 점수` 를 돌려줍니다.

쓰이는 곳: 15장 `weatherText`

??? success "풀이 보기"

    ```kotlin
    fun grade(score: Int): String = when (score) {
        !in 0..100 -> "잘못된 점수"      // 먼저 걸러 낸다
        in 90..100 -> "A"
        in 80..89 -> "B"
        in 70..79 -> "C"
        else -> "D"
    }

    fun main() {
        println(listOf(95, 80, 79, 0, 101).map { grade(it) })
    }
    ```

    실행 결과

    ```text
    [A, B, C, D, 잘못된 점수]
    ```

## 4. 숫자만 더하기

사용자가 적은 글자 목록 `"10", "사과", "", "25"` 에서 숫자로 바꿀 수 있는 것만 더하세요.

쓰이는 곳: 10장 입력 처리

??? success "풀이 보기"

    ```kotlin
    fun main() {
        val inputs = listOf("10", "사과", "", "25")
        val total = inputs.sumOf { it.toIntOrNull() ?: 0 }
        println(total)
    }
    ```

    실행 결과

    ```text
    35
    ```

## 5. 기본값이 있는 함수

이름과 이모지를 받아 인사말을 만드는 함수를 쓰세요. 이모지를 주지 않으면 👋 가 붙어야 합니다.

쓰이는 곳: Composable 의 `modifier: Modifier = Modifier`

??? success "풀이 보기"

    ```kotlin
    fun hello(name: String, emoji: String = "👋") = "$emoji $name 님, 안녕하세요"

    fun main() {
        println(hello("민지"))
        println(hello(name = "철수", emoji = "🎉"))
    }
    ```

    실행 결과

    ```text
    👋 민지 님, 안녕하세요
    🎉 철수 님, 안녕하세요
    ```

## 6. 조건에 맞는 것만

가격이 5,000원 이하인 메뉴의 이름만 뽑아 쉼표로 이어 출력하세요.

쓰이는 곳: 11장 즐겨찾기만 보기

??? success "풀이 보기"

    ```kotlin
    data class Menu(val name: String, val price: Int)

    fun main() {
        val menus = listOf(Menu("김밥", 3500), Menu("라면", 4500), Menu("돈가스", 9000))
        println(menus.filter { it.price <= 5000 }.joinToString(", ") { it.name })
    }
    ```

    실행 결과

    ```text
    김밥, 라면
    ```

## 7. 별점 높은 순서로 셋

영화 네 편을 별점이 높은 순서로 정렬해 위의 세 편만 번호를 붙여 출력하세요.

쓰이는 곳: 11장 정렬

??? success "풀이 보기"

    ```kotlin
    data class Movie(val title: String, val rating: Double)

    fun main() {
        val movies = listOf(Movie("가", 4.1), Movie("나", 4.8), Movie("다", 3.9), Movie("라", 4.5))
        movies.sortedByDescending { it.rating }
            .take(3)
            .forEachIndexed { i, m -> println("${i + 1}. ${m.title} ${m.rating}") }
    }
    ```

    실행 결과

    ```text
    1. 나 4.8
    2. 라 4.5
    3. 가 4.1
    ```

## 8. 갈래별로 묶기

여행지를 지역별로 묶고 지역마다 몇 곳인지 출력하세요.

쓰이는 곳: 11장 지역별 목록

??? success "풀이 보기"

    ```kotlin
    fun main() {
        val places = listOf("경복궁" to "서울", "해운대" to "부산", "남산타워" to "서울")
        val byRegion = places.groupBy { it.second }
        for ((region, list) in byRegion) println("$region ${list.size}곳")
    }
    ```

    실행 결과

    ```text
    서울 2곳
    부산 1곳
    ```

## 9. 일부만 바꾼 복사본

`copy` 를 써서 점수만 20점 올린 새 상태를 만들고, 원래 상태는 그대로인지 확인하세요.

쓰이는 곳: 13장 `_uiState.update { it.copy(...) }`

??? success "풀이 보기"

    ```kotlin
    data class QuizState(val index: Int = 0, val score: Int = 0)

    fun main() {
        val before = QuizState(index = 2, score = 40)
        val after = before.copy(score = before.score + 20)
        println(before)
        println(after)
    }
    ```

    실행 결과

    ```text
    QuizState(index=2, score=40)
    QuizState(index=2, score=60)
    ```

## 10. 목록에서 하나만 바꾸기

번호가 2인 할 일만 완료로 바꾼 **새 목록**을 만드세요. 원래 목록을 고치면 안 됩니다.

쓰이는 곳: 14장 할 일 체크

??? success "풀이 보기"

    ```kotlin
    data class Todo(val id: Int, val title: String, val isDone: Boolean = false)

    fun main() {
        val todos = listOf(Todo(1, "숙제"), Todo(2, "운동"), Todo(3, "청소"))
        val next = todos.map { if (it.id == 2) it.copy(isDone = !it.isDone) else it }
        next.forEach { println((if (it.isDone) "[x] " else "[ ] ") + it.title) }
    }
    ```

    실행 결과

    ```text
    [ ] 숙제
    [x] 운동
    [ ] 청소
    ```

## 11. 할 일을 함수로 넘기기

횟수와 람다를 받아 그만큼 실행하는 `repeatTask` 를 만들고, 마지막 람다를 괄호 밖으로 빼서 불러 보세요.

쓰이는 곳: `Button(onClick = { ... })`

??? success "풀이 보기"

    ```kotlin
    fun repeatTask(times: Int, task: (Int) -> Unit) {
        for (i in 1..times) task(i)
    }

    fun main() {
        repeatTask(3) { println("$it 번째 실행") }
    }
    ```

    실행 결과

    ```text
    1 번째 실행
    2 번째 실행
    3 번째 실행
    ```

## 12. 밖에서 못 바꾸는 값

10을 넘지 않는 카운터 클래스를 만드세요. `count` 는 밖에서 읽을 수만 있어야 합니다.

쓰이는 곳: 13장 `private val _uiState`

??? success "풀이 보기"

    ```kotlin
    class Counter(private val max: Int = 10) {
        var count = 0
            private set

        fun increase() { if (count < max) count++ }
    }

    fun main() {
        val counter = Counter()
        repeat(15) { counter.increase() }
        println(counter.count)
        // counter.count = 100   ← 이 줄은 오류가 납니다
    }
    ```

    실행 결과

    ```text
    10
    ```

## 13. 세 가지 상태

불러오는 중, 성공(글자), 실패(까닭) 세 상태를 `sealed interface` 로 만들고 `when` 으로 화면에 보일 글자를 정하세요.

쓰이는 곳: 15장 `WeatherUiState`

??? success "풀이 보기"

    ```kotlin
    sealed interface UiState {
        data object Loading : UiState
        data class Success(val text: String) : UiState
        data class Error(val reason: String) : UiState
    }

    fun message(state: UiState) = when (state) {      // 하나라도 빠뜨리면 컴파일러가 알려 준다
        UiState.Loading -> "불러오는 중이에요"
        is UiState.Success -> state.text
        is UiState.Error -> "문제가 생겼어요: ${state.reason}"
    }

    fun main() {
        println(message(UiState.Loading))
        println(message(UiState.Success("맑음 24°")))
        println(message(UiState.Error("인터넷 끊김")))
    }
    ```

    실행 결과

    ```text
    불러오는 중이에요
    맑음 24°
    문제가 생겼어요: 인터넷 끊김
    ```

## 14. 한 사람이 낼 돈

금액과 사람 수를 받아 한 사람이 낼 돈을 100원 단위로 **올림**해 돌려주세요. 사람 수가 0 이하이면 `null` 을 돌려주고, 출력할 때는 `사람 수를 확인해 주세요` 라고 알립니다.

쓰이는 곳: 10장 도전 과제 1

??? success "풀이 보기"

    ```kotlin
    fun splitBill(total: Int, people: Int): Int? {
        if (people <= 0) return null
        val unit = people * 100
        return (total + unit - 1) / unit * 100        // 정수 나눗셈으로 올림하기
    }

    fun main() {
        for ((total, people) in listOf(10000 to 3, 9000 to 3, 5000 to 0)) {
            println(splitBill(total, people)?.let { "${it}원" } ?: "사람 수를 확인해 주세요")
        }
    }
    ```

    실행 결과

    ```text
    3400원
    3000원
    사람 수를 확인해 주세요
    ```

👉 다 풀었다면 [06. Compose로 화면 그리기](06-compose-basics.md)로 가세요. 문법은 앱을 만들면서 가장 빨리 늡니다.
