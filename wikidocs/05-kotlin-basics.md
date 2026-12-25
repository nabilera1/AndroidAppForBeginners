> 🎯 **이번 장 목표**
>
> - 이 책의 앱을 만드는 데 꼭 필요한 Kotlin 문법만 빠르게 익힌다.
> - 변수, 함수, 조건문, 리스트, data class, 람다를 읽고 쓸 수 있다.

> 💡 **어디서 연습하나요?**
>
> 웹 브라우저에서 **<https://play.kotlinlang.org>** 에 접속하면 설치 없이 Kotlin을 바로 실행해 볼 수 있어요. 아래 예제를 붙여 넣고 ▶ 를 눌러 보세요.


## 1. 변수: val 과 var

![val과 var](https://raw.githubusercontent.com/nabilera1/AndroidAppForBeginners/main/docs/images/png/val-var.png)

```kotlin
fun main() {
    val name = "민지"        // val: 한 번 정하면 바꿀 수 없음
    var score = 10          // var: 나중에 바꿀 수 있음
    score = score + 5
    println("$name 의 점수는 $score 점")   // 민지 의 점수는 15 점
}
```

- 문자열 안에 `$변수` 또는 `${식}` 을 쓰면 값이 들어가요. (문자열 템플릿)
- **규칙: 일단 `val` 로 쓰고, 꼭 바꿔야 할 때만 `var`.** 실수가 확 줄어요.

### 자주 쓰는 자료형

| 자료형 | 예시 | 설명 |
|---|---|---|
| `Int` | `10`, `-3` | 정수 |
| `Double` | `3.14`, `50000.0` | 소수 |
| `String` | `"안녕"` | 글자 |
| `Boolean` | `true`, `false` | 참/거짓 |

```kotlin
val age: Int = 17          // 자료형을 직접 써도 되고
val height = 165.5         // 생략하면 Kotlin이 알아서 Double로 정해요 (타입 추론)
```

## 2. null 안전: 값이 없을 수도 있을 때

앱에서는 "사용자가 아무것도 입력하지 않음"처럼 **값이 없는** 경우가 자주 생겨요. Kotlin은 이걸 `?` 로 표시해 실수를 막아 줘요.

```kotlin
val input = "abc"
val number: Double? = input.toDoubleOrNull()   // 숫자로 못 바꾸면 null
val safe = number ?: 0.0                       // ?: (엘비스 연산자) null이면 0.0 사용
println(safe)   // 0.0
```

10장 팁 계산기에서 바로 이 코드를 써요!

## 3. 함수

```kotlin
fun add(a: Int, b: Int): Int {
    return a + b
}

fun greet(name: String = "친구") = "안녕, $name!"   // 한 줄 함수 + 기본값

fun main() {
    println(add(3, 4))        // 7
    println(greet())          // 안녕, 친구!
    println(greet(name = "철수"))  // 이름 붙여 전달 (Compose에서 아주 많이 씀)
}
```

## 4. 조건: if 와 when

```kotlin
val score = 85
val grade = if (score >= 90) "A" else "B"     // if 도 값을 돌려줘요

val weather = when (code) {                    // when: 여러 경우 나누기
    0 -> "맑음"
    1, 2, 3 -> "구름"
    in 61..67 -> "비"
    else -> "알 수 없음"
}
```

15장 날씨 앱에서 날씨 코드를 글자로 바꿀 때 `when` 을 씁니다.

## 5. 리스트와 반복

```kotlin
val fruits = listOf("사과", "바나나", "포도")      // 읽기 전용 리스트
val todos = mutableListOf("숙제")                 // 바꿀 수 있는 리스트
todos.add("운동")

for (f in fruits) println(f)

// 실전에서 정말 자주 쓰는 함수들
val long = fruits.filter { it.length >= 3 }      // [바나나]
val withMark = fruits.map { "🍎 $it" }           // [🍎 사과, 🍎 바나나, 🍎 포도]
println(fruits.size)                              // 3
```

## 6. data class: 데이터 묶음

여행지 하나에는 이름, 지역, 별점이 함께 있죠. 이렇게 **여러 값을 한 덩어리로** 묶을 때 `data class` 를 씁니다.

```kotlin
data class Place(
    val id: Int,
    val name: String,
    val region: String,
    val rating: Double
)

val p = Place(1, "경복궁", "서울", 4.8)
println(p.name)                       // 경복궁
val p2 = p.copy(rating = 4.9)          // 일부만 바꾼 복사본
```

11장 목록 앱, 14장 할 일 앱, 15장 날씨 앱 모두 data class 가 주인공이에요.

## 7. 람다: 이름 없는 함수

**"버튼을 누르면 이걸 해 줘"** 처럼 나중에 실행할 코드를 전달할 때 써요. Compose에서 가장 많이 보게 될 모양이에요.

```kotlin
val sayHi = { name: String -> println("Hi $name") }
sayHi("민지")

// 마지막 인자가 람다면 괄호 밖으로 뺄 수 있어요
Button(onClick = { count++ }) {     // onClick 에 람다 전달
    Text("+1")                      // 버튼 안 내용도 람다!
}
```

> ℹ️ **it 이 뭐예요?**
>
> 매개변수가 하나뿐인 람다는 이름을 생략하고 `it` 으로 부를 수 있어요. `fruits.filter { it.length >= 3 }` 의 `it` 은 각 과일이에요.


## 8. 클래스 맛보기

```kotlin
class Counter {
    var count = 0
        private set              // 밖에서는 읽기만, 바꾸기는 안에서만
    fun increase() { count++ }
}
```

13장 ViewModel 이 바로 이런 클래스예요.

## 한 장 요약

| 문법 | 모양 | 앱에서 쓰이는 곳 |
|---|---|---|
| 변수 | `val` / `var` | 모든 곳 |
| null 처리 | `toDoubleOrNull() ?: 0.0` | 입력값 처리 |
| 함수 | `fun 이름(값: 타입): 타입` | Composable, 계산 |
| 조건 | `if`, `when` | 화면 분기, 코드 변환 |
| 리스트 | `listOf`, `filter`, `map` | 목록 화면 |
| data class | `data class Todo(...)` | 데이터 모델 |
| 람다 | `{ ... }` | 버튼 클릭, 콜백 |

## 확인 문제

1. 다음 중 오류가 나는 줄은?
    ```kotlin
    val a = 1
    var b = 2
    a = 3
    b = 4
    ```
2. `"12a".toIntOrNull() ?: -1` 의 결과는?

> ✅ **정답 보기**
>
> 1. `a = 3` (val 은 다시 넣을 수 없어요)
> 2. `-1` ("12a"는 숫자로 바꿀 수 없어 null → 엘비스 연산자로 -1)


문법이 손에 익을 때까지 더 풀어 보고 싶다면 [부록 E. Kotlin 연습 문제 14](https://nabilera1.github.io/AndroidAppForBeginners/a5-kotlin-drill/)로 가세요.

👉 [06. Compose로 화면 그리기](https://wikidocs.net/519901)
