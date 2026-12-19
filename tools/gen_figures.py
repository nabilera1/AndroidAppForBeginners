"""교재 그림(SVG)을 만든다.  python3 tools/gen_figures.py docs/images"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from svglib import Svg, C  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "docs/images"
os.makedirs(OUT, exist_ok=True)


def save(s, name):
    s.save(os.path.join(OUT, name))
    print("wrote", name)


# ---------------------------------------------------------------- 표지
def cover():
    s = Svg(1000, 420, bg="#0B3D2E")
    s.add('<circle cx="860" cy="80" r="160" fill="#14553F"/><circle cx="120" cy="400" r="140" fill="#14553F"/>')
    # 안드로이드 머리
    x, y = 770, 170
    s.add(f'<path d="M{x-90},{y+60} A90,90 0 0 1 {x+90},{y+60} Z" fill="{C["green"]}"/>')
    s.add(f'<circle cx="{x-40}" cy="{y+20}" r="9" fill="#0B3D2E"/><circle cx="{x+40}" cy="{y+20}" r="9" fill="#0B3D2E"/>')
    s.add(f'<line x1="{x-55}" y1="{y-45}" x2="{x-75}" y2="{y-80}" stroke="{C["green"]}" stroke-width="8" stroke-linecap="round"/>')
    s.add(f'<line x1="{x+55}" y1="{y-45}" x2="{x+75}" y2="{y-80}" stroke="{C["green"]}" stroke-width="8" stroke-linecap="round"/>')
    s.add(f'<rect x="{x-90}" y="{y+72}" width="180" height="110" rx="18" fill="{C["green"]}"/>')
    s.text(x, y + 127, "{ }", 46, "#0B3D2E", "bold")
    s.text(60, 120, "왕초보를 위한", 30, C["green"], "bold", "start")
    s.text(60, 180, "안드로이드 스튜디오로", 44, C["white"], "bold", "start")
    s.text(60, 240, "나만의 앱 만들기", 44, C["white"], "bold", "start")
    s.text(60, 305, "Kotlin + Jetpack Compose  ·  설치부터 실전 앱 8개, 배포까지", 18, "#A8E6C1", "normal", "start")
    for i, t in enumerate(["카운터", "명함", "팁 계산기", "여행지 목록", "화면 이동", "퀴즈", "할 일", "날씨"]):
        s.box(60 + i * 72 if i < 0 else 60 + sum([64] * i) + i * 8, 340, 64, 30, t, fill="#14553F", stroke="#3DDC84", size=11, color=C["white"], rx=15, sw=1.5)
    save(s, "cover.svg")


# ---------------------------------------------------------------- 로드맵
def roadmap():
    s = Svg(1000, 460)
    s.title("이 책의 학습 로드맵", "왼쪽부터 차례대로 따라오면 마지막에는 인터넷과 데이터베이스를 쓰는 앱을 만들 수 있어요")
    stages = [
        ("1단계  준비", C["blue"], C["blue_l"], ["앱이 만들어지는 과정", "설치와 에뮬레이터", "첫 앱 실행", "프로젝트 구조"]),
        ("2단계  기초", C["purple"], C["purple_l"], ["Kotlin 한 장 정리", "Compose 화면 그리기", "레이아웃과 Modifier", "상태 · 카운터 앱"]),
        ("3단계  실전 앱", C["green_d"], C["green_l"], ["명함 · 팁 계산기", "목록(LazyColumn)", "화면 이동 · ViewModel", "Room DB · 인터넷 API"]),
        ("4단계  완성", C["orange_d"], C["orange_l"], ["테마와 앱 아이콘", "내 폰에 설치", "Play 스토어 배포", "오류 해결 부록"]),
    ]
    w, gap, x0 = 215, 30, 32
    for i, (name, col, light, items) in enumerate(stages):
        x = x0 + i * (w + gap)
        s.box(x, 95, w, 52, name, fill=col, stroke=col, color=C["white"], size=18)
        s.box(x, 160, w, 270, "", fill=light, stroke=col, sw=1.5)
        for j, it in enumerate(items):
            s.circle(x + 28, 200 + j * 60, 13, col, label=str(j + 1), size=13)
            s.text(x + 50, 200 + j * 60, it, 15, C["ink"], "bold", "start")
        if i < 3:
            s.arrow(x + w + 3, 121, x + w + gap - 3, 121, col, sw=3)
    save(s, "roadmap.svg")


# ---------------------------------------------------------------- 빌드 과정
def build_flow():
    s = Svg(1000, 360)
    s.title("내가 쓴 코드가 휴대폰 앱이 되기까지", "안드로이드 스튜디오의 ▶ 실행 버튼 한 번에 아래 과정이 자동으로 일어나요")
    s.box(30, 100, 190, 70, "Kotlin 코드", sub="MainActivity.kt", fill=C["purple_l"], stroke=C["purple"])
    s.box(30, 190, 190, 70, "리소스", sub="그림 · 글자 · 아이콘", fill=C["orange_l"], stroke=C["orange"])
    s.box(300, 130, 200, 100, "Gradle 빌드", sub="번역 + 포장 (컴파일)", fill=C["blue_l"], stroke=C["blue"], size=19)
    s.box(580, 130, 160, 100, "APK", sub="설치 파일 (.apk)", fill=C["green_l"], stroke=C["green_d"], size=22)
    s.arrow(220, 135, 298, 165, C["purple"])
    s.arrow(220, 225, 298, 195, C["orange_d"])
    s.arrow(500, 180, 578, 180, C["blue"], "포장 완료")
    px, py, pw, ph = s.phone(800, 80, 150, 260, title="")
    s.text(px + pw/2, py + 90, "Hello", 20, C["ink"], "bold")
    s.text(px + pw/2, py + 120, "Android!", 20, C["green_d"], "bold")
    s.arrow(740, 180, 798, 180, C["green_d"])
    s.text(770, 245, "설치·실행", 13, C["green_d"], "bold")
    s.text(500, 300, "※ 처음 한 번은 필요한 도구를 내려받느라 몇 분 걸릴 수 있어요. 두 번째부터는 훨씬 빨라집니다.", 14, C["gray"])
    save(s, "build-flow.svg")


# ---------------------------------------------------------------- 설치 단계
def install_steps():
    s = Svg(1000, 300)
    s.title("설치는 4단계면 끝!")
    steps = [("1", "내려받기", "developer.android.com\n/studio"), ("2", "설치 마법사", "Next만 누르면\n기본 설정 완료"),
             ("3", "SDK 받기", "첫 실행 때\n자동 다운로드"), ("4", "에뮬레이터", "가상 휴대폰\n만들기")]
    cols = [C["blue"], C["purple"], C["orange_d"], C["green_d"]]
    for i, (n, t, d) in enumerate(steps):
        x = 40 + i * 240
        s.circle(x + 90, 110, 30, cols[i], label=n, size=24)
        s.text(x + 90, 168, t, 19, C["ink"], "bold")
        s.text(x + 90, 222, d, 14, C["gray"])
        if i < 3:
            s.arrow(x + 130, 110, x + 290, 110, C["line"], sw=3)
    save(s, "install-steps.svg")


# ---------------------------------------------------------------- IDE 화면 구성
def studio_layout():
    s = Svg(1000, 560, bg="#F8F9FA")
    s.title("안드로이드 스튜디오 화면 둘러보기")
    X, Y, W, H = 40, 70, 920, 450
    s.add(f'<rect x="{X}" y="{Y}" width="{W}" height="{H}" rx="10" fill="#2B2D30"/>')
    # 툴바
    s.add(f'<rect x="{X}" y="{Y}" width="{W}" height="40" rx="10" fill="#3C3F41"/>')
    s.text(X + 20, Y + 20, "MyFirstApp", 13, "#DFE1E5", "bold", "start")
    s.box(X + 640, Y + 8, 120, 24, "Pixel 9", fill="#4E5157", stroke="#4E5157", size=12, color="#DFE1E5", rx=6, weight="normal")
    s.add(f'<polygon points="{X+780},{Y+10} {X+780},{Y+30} {X+797},{Y+20}" fill="{C["green"]}"/>')
    s.add(f'<rect x="{X+812}" y="{Y+11}" width="16" height="18" rx="3" fill="#E57373"/>')
    # 프로젝트 창
    s.add(f'<rect x="{X+10}" y="{Y+50}" width="200" height="300" rx="6" fill="#313335"/>')
    tree = ["app/", "  kotlin+java/", "    com.example.../", "      MainActivity.kt", "  res/", "  manifests/", "Gradle Scripts/", "  build.gradle.kts"]
    for i, t in enumerate(tree):
        s.text(X + 22, Y + 72 + i * 22, t, 12, "#BBBBBB" if i != 3 else C["green"], "normal", "start", mono=True)
    # 편집기
    s.add(f'<rect x="{X+220}" y="{Y+50}" width="420" height="300" rx="6" fill="#1E1F22"/>')
    code = ["@Composable", "fun Greeting(name: String) {", "    Text(", '        text = "Hello $name!"', "    )", "}"]
    for i, t in enumerate(code):
        s.text(X + 236, Y + 80 + i * 24, t, 13, ["#BBB529", "#CC7832", "#FFC66D", "#6A8759", "#A9B7C6", "#A9B7C6"][i], "normal", "start", mono=True)
    # 미리보기
    s.add(f'<rect x="{X+650}" y="{Y+50}" width="260" height="300" rx="6" fill="#313335"/>')
    s.add(f'<rect x="{X+715}" y="{Y+70}" width="130" height="250" rx="12" fill="#FBFDF8"/>')
    s.text(X + 780, Y + 110, "Hello Android!", 12, C["ink"], "bold")
    # 하단 Logcat
    s.add(f'<rect x="{X+10}" y="{Y+360}" width="{W-20}" height="80" rx="6" fill="#1E1F22"/>')
    s.text(X + 24, Y + 380, "Logcat   Build   Terminal", 12, "#DFE1E5", "bold", "start")
    s.text(X + 24, Y + 410, "D/MainActivity: 버튼이 눌렸어요!", 12, "#6A8759", "normal", "start", mono=True)
    # 번호 배지와 설명
    tags = [(X + 110, Y + 50, "1", "프로젝트 창: 파일 목록"), (X + 430, Y + 50, "2", "편집기: 코드를 쓰는 곳"),
            (X + 780, Y + 50, "3", "미리보기: 화면을 바로 확인"), (X + 788, Y + 2, "4", "기기 선택 + ▶ 실행"),
            (X + 470, Y + 360, "5", "Logcat: 앱이 남긴 메시지")]
    for (tx, ty, n, _) in tags:
        s.circle(tx, ty, 14, C["orange"], label=n, size=14, color=C["ink"])
    legend = "   ".join(f"{n} {d}" for (_, _, n, d) in tags)
    s.text(500, 540, legend, 13, C["ink"], "bold")
    save(s, "studio-layout.svg")


# ---------------------------------------------------------------- 새 프로젝트
def new_project():
    s = Svg(1000, 330)
    s.title("새 프로젝트 만들기 순서")
    items = [("New Project", "File > New >\nNew Project..."), ("Empty Activity", "Compose 화면이\n준비된 템플릿"),
             ("이름 정하기", "Name: MyFirstApp\nLanguage: Kotlin"), ("Minimum SDK", "API 26 이상 권장\n(대부분의 폰 지원)"), ("Finish", "Gradle 동기화가\n끝날 때까지 대기")]
    for i, (t, d) in enumerate(items):
        x = 25 + i * 194
        s.box(x, 90, 170, 60, t, fill=C["green_l"] if i in (1, 4) else C["blue_l"], stroke=C["green_d"] if i in (1, 4) else C["blue"], size=17)
        s.text(x + 85, 205, d, 14, C["gray"])
        if i < 4:
            s.arrow(x + 172, 120, x + 192, 120, C["gray"])
    s.text(500, 290, "★ 템플릿은 꼭 'Empty Activity'(Compose)를 고르세요. 'Empty Views Activity'는 옛날 XML 방식이에요.", 15, C["red"], "bold")
    save(s, "new-project.svg")


# ---------------------------------------------------------------- 프로젝트 구조
def project_tree():
    s = Svg(1000, 520)
    s.title("프로젝트 구조: 꼭 알아야 할 5곳만 기억하세요")
    rows = [
        (0, "app/", None, None),
        (1, "manifests/", None, None),
        (2, "AndroidManifest.xml", "① 앱의 신분증: 앱 이름, 아이콘, 권한(인터넷 등)", C["orange_d"]),
        (1, "kotlin+java/com.example.myfirstapp/", None, None),
        (2, "MainActivity.kt", "② 앱이 시작되는 곳: 화면 코드를 여기에 써요", C["purple"]),
        (2, "ui.theme/ (Color.kt, Theme.kt ...)", "③ 앱 전체의 색과 글꼴", C["blue"]),
        (1, "res/", None, None),
        (2, "drawable/ mipmap/ values/", "④ 그림, 앱 아이콘, 글자(strings.xml)", C["green_d"]),
        (0, "Gradle Scripts/", None, None),
        (1, "build.gradle.kts (Module :app)", "⑤ 라이브러리 추가 · 앱 버전 설정", C["red"]),
        (1, "libs.versions.toml", "   라이브러리 버전 목록표", C["gray"]),
    ]
    for i, (depth, name, note, col) in enumerate(rows):
        y = 90 + i * 38
        x = 40 + depth * 30
        s.text(x, y, name, 15, C["ink"], "bold" if note else "normal", "start", mono=True)
        if note:
            s.line(470, y, 500, y, col or C["gray"], 2, dash=True)
            s.text(510, y, note, 15, col, "bold", "start")
    save(s, "project-tree.svg")


# ---------------------------------------------------------------- val / var
def val_var():
    s = Svg(1000, 330)
    s.title("변수는 이름표가 붙은 상자", "val은 한 번 넣으면 못 바꾸는 상자, var는 언제든 바꿀 수 있는 상자")

    def chest(x, label, value, locked, col, light):
        s.box(x, 110, 200, 130, "", fill=light, stroke=col, sw=3)
        s.add(f'<rect x="{x-10}" y="96" width="220" height="30" rx="8" fill="{col}"/>')
        s.text(x + 100, 111, label, 16, C["white"], "bold")
        s.text(x + 100, 180, value, 26, C["ink"], "bold", mono=True)
        s.text(x + 100, 270, "잠금: 바꿀 수 없음 (권장)" if locked else "열림: 바꿀 수 있음", 15, col, "bold")
    chest(90, "val name", '"민지"', True, C["blue"], C["blue_l"])
    chest(390, "var score", "10 → 20", False, C["orange_d"], C["orange_l"])
    s.code(680, 105, 290, ['val name = "민지"', 'name = "철수"  // 오류!', "", "var score = 10", "score = 20     // OK"], size=14,
           highlight={1: "#FF8A80", 4: "#B9F6CA"})
    save(s, "val-var.svg")


# ---------------------------------------------------------------- Composable 트리
def compose_tree():
    s = Svg(1000, 430)
    s.title("Compose 화면 = 작은 블록(@Composable 함수)을 조립한 나무", "함수가 함수를 부르면 화면에서는 상자 안에 상자가 들어가요")
    s.code(30, 90, 380, ["@Composable", "fun ProfileScreen() {", "    Column {", '        Text("안녕하세요")', '        Text("저는 민지예요")', "        Button(onClick = { }) {", '            Text("팔로우")', "        }", "    }", "}"], size=14,
           highlight={2: "#80CBC4", 3: "#FFD54F", 4: "#FFD54F", 5: "#F48FB1", 6: "#FFD54F"})
    # 트리
    s.box(560, 90, 160, 44, "ProfileScreen", fill=C["purple_l"], stroke=C["purple"], size=15)
    s.box(560, 170, 160, 44, "Column", fill=C["green_l"], stroke=C["green_d"], size=15)
    s.arrow(640, 134, 640, 168)
    for i, (t, f, st) in enumerate([("Text", C["orange_l"], C["orange"]), ("Text", C["orange_l"], C["orange"]), ("Button", C["red_l"], C["red"])]):
        x = 450 + i * 140
        s.box(x, 260, 110, 44, t, fill=f, stroke=st, size=15)
        s.arrow(640, 214, x + 55, 258)
    s.box(730, 345, 110, 44, "Text", fill=C["orange_l"], stroke=C["orange"], size=15)
    s.arrow(785, 304, 785, 343)
    # 미니 폰
    px, py, pw, ph = s.phone(870, 90, 110, 220, title="")
    s.text(px + pw/2, py + 40, "안녕하세요", 12, C["ink"], "bold")
    s.text(px + pw/2, py + 62, "저는 민지예요", 11, C["ink"])
    s.button(px + 15, py + 80, pw - 30, 26, "팔로우", size=11)
    save(s, "compose-tree.svg")


# ---------------------------------------------------------------- 레이아웃 3종
def layouts():
    s = Svg(1000, 380)
    s.title("기본 레이아웃 3총사", "Column은 세로로, Row는 가로로, Box는 겹쳐서 쌓아요")
    cols = [C["blue"], C["orange"], C["green_d"]]
    names = ["Column  (세로 쌓기)", "Row  (가로 나열)", "Box  (겹쳐 쌓기)"]
    for i in range(3):
        x = 40 + i * 320
        s.box(x, 90, 280, 230, "", fill=C["gray_l"], stroke=cols[i], sw=2.5)
        s.text(x + 140, 345, names[i], 17, cols[i], "bold")
    # Column
    for j, t in enumerate(["A", "B", "C"]):
        s.box(110, 110 + j * 68, 140, 54, t, fill=C["blue_l"], stroke=C["blue"], size=20)
    # Row
    for j, t in enumerate(["A", "B", "C"]):
        s.box(380 + j * 85, 175, 70, 70, t, fill=C["orange_l"], stroke=C["orange"], size=20)
    # Box
    s.box(710, 110, 220, 190, "", fill="#CDEFD9", stroke=C["green_d"])
    s.text(820, 135, "A (배경 사진)", 14, C["green_d"], "bold")
    s.box(745, 170, 150, 90, "", fill=C["white"], stroke=C["green_d"])
    s.text(820, 200, "B (카드)", 14, C["green_d"], "bold")
    s.box(860, 235, 60, 50, "C", fill=C["green"], stroke=C["green_d"], size=18)
    save(s, "layouts.svg")


# ---------------------------------------------------------------- Modifier 순서
def modifier_order():
    s = Svg(1000, 360)
    s.title("Modifier는 위에서부터 차례로 적용돼요", "같은 재료라도 순서를 바꾸면 결과가 달라집니다")
    s.code(40, 90, 400, ["Text(", '  "안녕",', "  modifier = Modifier", "    .background(Color.Yellow)", "    .padding(24.dp)", ")"], size=14, highlight={3: "#FFD54F", 4: "#80CBC4"})
    s.code(540, 90, 400, ["Text(", '  "안녕",', "  modifier = Modifier", "    .padding(24.dp)", "    .background(Color.Yellow)", ")"], size=14, highlight={4: "#FFD54F", 3: "#80CBC4"})
    # 결과
    s.add(f'<rect x="140" y="270" width="200" height="70" fill="#FFF176" stroke="{C["line"]}"/>')
    s.text(240, 305, "안녕", 18, C["ink"], "bold")
    s.text(240, 255, "① 노란 배경 → 안쪽 여백", 14, C["gray"], "bold")
    s.add(f'<rect x="640" y="270" width="200" height="70" fill="none" stroke="{C["line"]}" stroke-dasharray="5 5"/>')
    s.add('<rect x="712" y="294" width="56" height="22" fill="#FFF176"/>')
    s.text(740, 305, "안녕", 18, C["ink"], "bold")
    s.text(740, 255, "② 바깥 여백 → 글자만 노란색", 14, C["gray"], "bold")
    save(s, "modifier-order.svg")


# ---------------------------------------------------------------- 상태 순환
def state_cycle():
    s = Svg(1000, 430)
    s.title("상태(State)가 바뀌면 화면이 스스로 다시 그려져요", "Compose에서는 '화면을 고쳐라'라고 명령하지 않고, 데이터(상태)만 바꿉니다")
    cx, cy, r = 360, 250, 130
    pts = [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)]
    labels = [("① 사용자가 버튼 클릭", C["blue"], C["blue_l"]), ("② 상태 변경\ncount = 1", C["orange_d"], C["orange_l"]),
              ("③ 재구성\n(Recomposition)", C["purple"], C["purple_l"]), ("④ 화면에\n'1'이 표시", C["green_d"], C["green_l"])]
    for (x, y), (t, col, light) in zip(pts, labels):
        s.box(x - 95, y - 34, 190, 68, t, fill=light, stroke=col, size=15)
    s.arrow(cx + 95, cy - r + 10, cx + r - 10, cy - 34, C["gray"], curve=-30)
    s.arrow(cx + r - 10, cy + 34, cx + 95, cy + r - 10, C["gray"], curve=30)
    s.arrow(cx - 95, cy + r - 10, cx - r + 10, cy + 34, C["gray"], curve=30)
    s.arrow(cx - r + 10, cy - 34, cx - 95, cy - r + 10, C["gray"], curve=-30)
    s.code(600, 120, 370, ["var count by remember {", "    mutableIntStateOf(0)", "}", "", 'Text("$count")', "Button(onClick = { count++ }) {", '    Text("+1")', "}"], size=14,
           highlight={0: "#FFD54F", 1: "#FFD54F", 4: "#B9F6CA", 5: "#90CAF9"})
    s.text(785, 375, "remember: 다시 그려도 값을 기억해요", 14, C["gray"], "bold")
    save(s, "state-cycle.svg")


# ---------------------------------------------------------------- 휴대폰 화면들
def phone_counter():
    s = Svg(560, 470, bg="#F8F9FA")
    px, py, pw, ph = s.phone(40, 15, 220, 440, title="카운터")
    s.text(px + pw/2, py + 120, "3", 72, C["green_d"], "bold")
    s.text(px + pw/2, py + 175, "번 눌렀어요", 15, C["gray"])
    s.button(px + 25, py + 220, 70, 40, "-1", fill=C["gray"])
    s.button(px + pw - 95, py + 220, 70, 40, "+1")
    s.button(px + 45, py + 280, pw - 90, 36, "초기화", fill=C["red"], outline=True)
    s.text(410, 120, "완성 화면", 20, C["ink"], "bold")
    for i, t in enumerate(["· 큰 숫자 = 상태(count)", "· +1, -1 버튼 = 상태 변경", "· 초기화 = 0으로 되돌리기", "· 0 아래로는 내려가지 않기"]):
        s.text(300, 170 + i * 40, t, 15, C["ink"], "normal", "start")
    save(s, "phone-counter.svg")


def card_layout():
    s = Svg(1000, 500, bg="#F8F9FA")
    px, py, pw, ph = s.phone(40, 20, 240, 460, title="")
    s.add(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#073042" rx="14"/>')
    s.circle(px + pw/2, py + 100, 46, C["green"], label="MJ", size=30)
    s.text(px + pw/2, py + 175, "김민지", 26, C["white"], "bold")
    s.text(px + pw/2, py + 205, "Android 개발자", 14, C["green"], "bold")
    for i, (ic, t) in enumerate([("☎", "010-1234-5678"), ("@", "@minji_dev"), ("M", "minji@example.com")]):
        s.text(px + 40, py + 290 + i * 34, ic, 14, C["green"], "bold")
        s.text(px + 62, py + 290 + i * 34, t, 13, C["white"], "normal", "start")
    # 구조도
    s.text(640, 40, "화면을 상자로 나눠 보면", 20, C["ink"], "bold")
    s.box(340, 70, 620, 400, "", fill=C["white"], stroke=C["green_d"], dash=True)
    s.text(360, 92, "Column (전체, 세로 가운데 정렬)", 14, C["green_d"], "bold", "start")
    s.box(370, 110, 560, 160, "", fill=C["blue_l"], stroke=C["blue"])
    s.text(390, 130, "Column  ← 위쪽: 로고 + 이름 + 직함", 14, C["blue"], "bold", "start")
    for i, t in enumerate(["Image (로고)", "Text (이름)", "Text (직함)"]):
        s.box(400 + i * 175, 160, 160, 80, t, fill=C["white"], stroke=C["blue"], size=14)
    s.box(370, 290, 560, 160, "", fill=C["orange_l"], stroke=C["orange"])
    s.text(390, 310, "Column  ← 아래쪽: 연락처 3줄", 14, C["orange_d"], "bold", "start")
    for i in range(3):
        s.box(400, 330 + i * 38, 500, 32, "", fill=C["white"], stroke=C["orange"], sw=1.5)
        s.text(415, 346 + i * 38, "Row  →   Icon   +   Text", 13, C["orange_d"], "bold", "start")
    save(s, "card-layout.svg")


def tip_flow():
    s = Svg(1000, 480, bg="#F8F9FA")
    px, py, pw, ph = s.phone(30, 15, 220, 450, title="팁 계산기")
    s.text(px + 16, py + 30, "식사 금액", 12, C["gray"], "bold", "start")
    s.box(px + 14, py + 42, pw - 28, 40, "", fill=C["white"], stroke=C["green_d"], rx=6)
    s.text(px + 26, py + 62, "50000", 15, C["ink"], "normal", "start")
    s.text(px + 16, py + 105, "팁 비율 (%)", 12, C["gray"], "bold", "start")
    s.box(px + 14, py + 117, pw - 28, 40, "", fill=C["white"], stroke=C["line"], rx=6)
    s.text(px + 26, py + 137, "15", 15, C["ink"], "normal", "start")
    s.text(px + 16, py + 185, "올림하기", 13, C["ink"], "bold", "start")
    s.add(f'<rect x="{px+pw-60}" y="{py+173}" width="44" height="24" rx="12" fill="{C["green_d"]}"/><circle cx="{px+pw-28}" cy="{py+185}" r="9" fill="#fff"/>')
    s.text(px + pw/2, py + 250, "팁 금액", 13, C["gray"], "bold")
    s.text(px + pw/2, py + 285, "₩7,500", 30, C["green_d"], "bold")
    s.text(640, 45, "입력이 결과로 바뀌는 흐름", 20, C["ink"], "bold")
    steps = [("TextField", "사용자가 입력한 글자\n\"50000\"", C["blue"], C["blue_l"]),
             ("toDoubleOrNull()", "글자 → 숫자 50000.0\n(잘못된 입력이면 0.0)", C["purple"], C["purple_l"]),
             ("calculateTip()", "50000 × 15% = 7500", C["orange_d"], C["orange_l"]),
             ("NumberFormat", "7500 → \"₩7,500\"", C["green_d"], C["green_l"])]
    for i, (t, d, col, light) in enumerate(steps):
        y = 80 + i * 95
        s.box(330, y, 230, 70, t, fill=light, stroke=col, size=16)
        s.text(780, y + 35, d, 15, C["ink"])
        s.line(562, y + 35, 640, y + 35, col, 2, dash=True)
        if i < 3:
            s.arrow(445, y + 72, 445, y + 93, col)
    save(s, "tip-flow.svg")


def lazy_list():
    s = Svg(1000, 520, bg="#F8F9FA")
    s.title("LazyColumn: 화면에 보이는 것만 만든다")
    # 데이터 목록
    s.text(150, 80, "데이터 (List<Place>)", 16, C["ink"], "bold")
    places = ["경복궁", "남산타워", "해운대", "한라산", "전주한옥마을", "경주 불국사", "안동 하회마을", "설악산", "여수 밤바다", "부산 감천마을"]
    for i, p in enumerate(places):
        s.box(60, 100 + i * 39, 180, 32, f"{i}. {p}", fill=C["white"], stroke=C["line"], size=13, weight="normal", rx=6, sw=1.5)
    # 폰 뷰포트
    px, py, pw, ph = s.phone(400, 60, 240, 440, title="가 볼 만한 곳")
    for i in range(5):
        y = py + 10 + i * 70
        s.box(px + 10, y, pw - 20, 60, "", fill=C["white"], stroke=C["line"], rx=10, sw=1.5)
        s.add(f'<rect x="{px+18}" y="{y+8}" width="44" height="44" rx="8" fill="{[C["blue_l"], C["green_l"], C["orange_l"], C["purple_l"], C["red_l"]][i]}"/>')
        s.text(px + 74, y + 22, places[i], 14, C["ink"], "bold", "start")
        s.text(px + 74, y + 42, "★ 4.8 · 서울" if i < 2 else "★ 4.7", 11, C["gray"], "normal", "start")
    for i in range(5):
        s.arrow(242, 116 + i * 39, px + 8, py + 40 + i * 70, C["green_d"], sw=1.5)
    s.box(700, 130, 270, 110, "화면에 보이는 5개만\n실제로 그림", fill=C["green_l"], stroke=C["green_d"], size=16)
    s.box(700, 270, 270, 110, "스크롤하면 새로 보이는 것을\n그때그때 그림", fill=C["blue_l"], stroke=C["blue"], size=15)
    s.text(835, 420, "→ 1만 개여도 빠르고 메모리 절약!", 15, C["red"], "bold")
    save(s, "lazy-list.svg")


def nav_graph():
    s = Svg(1000, 470, bg="#F8F9FA")
    s.title("Navigation: 화면은 '주소(route)'로 찾아가요")
    s.box(300, 80, 400, 50, "NavHost  (화면을 바꿔 끼우는 액자)", fill=C["purple_l"], stroke=C["purple"], size=16)
    s.box(120, 180, 220, 80, "Home", sub='route = Home', fill=C["blue_l"], stroke=C["blue"], size=20)
    s.box(660, 180, 220, 80, "Detail", sub='route = Detail(id = 3)', fill=C["green_l"], stroke=C["green_d"], size=20)
    s.arrow(342, 205, 658, 205, C["green_d"], "navController.navigate(Detail(3))", size=14)
    s.arrow(658, 240, 342, 240, C["blue"], "navController.popBackStack()  또는  ◀ 뒤로가기", size=14, ly=18)
    s.arrow(500, 130, 230, 178, C["purple"], dash=True)
    s.arrow(500, 130, 770, 178, C["purple"], dash=True)
    # 백스택
    s.text(500, 300, "백 스택(Back Stack): 지나온 화면을 접시처럼 쌓아 둠", 16, C["ink"], "bold")
    for k, stack in enumerate([["Home"], ["Home", "Detail(3)"], ["Home"]]):
        x = 200 + k * 230
        for j, name in enumerate(stack):
            s.box(x, 420 - (j + 1) * 38, 140, 34, name, fill=C["blue_l"] if name == "Home" else C["green_l"], stroke=C["blue"] if name == "Home" else C["green_d"], size=14, rx=6)
        s.line(x - 10, 424, x + 150, 424, C["ink"], 3)
        if k < 2:
            s.arrow(x + 160, 400, x + 220, 400, C["gray"], ["이동", "뒤로"][k], size=13)
    save(s, "nav-graph.svg")


def viewmodel():
    s = Svg(1000, 470, bg="#F8F9FA")
    s.title("ViewModel: 화면과 데이터를 나누는 정리 상자", "상태는 아래로(↓) 흐르고, 이벤트는 위로(↑) 올라가요 — 단방향 데이터 흐름")
    s.box(80, 110, 300, 300, "", fill=C["white"], stroke=C["blue"], sw=2.5)
    s.text(230, 135, "UI (Composable)", 18, C["blue"], "bold")
    s.text(230, 175, "그리기만 담당", 14, C["gray"])
    s.box(120, 210, 220, 50, "Text(문제)", fill=C["blue_l"], stroke=C["blue"], size=15)
    s.box(120, 280, 220, 50, "Button(정답 선택)", fill=C["blue_l"], stroke=C["blue"], size=15)
    s.box(620, 110, 300, 300, "", fill=C["white"], stroke=C["purple"], sw=2.5)
    s.text(770, 135, "QuizViewModel", 18, C["purple"], "bold")
    s.text(770, 175, "데이터와 규칙 담당", 14, C["gray"])
    s.box(660, 210, 220, 50, "uiState (StateFlow)", fill=C["purple_l"], stroke=C["purple"], size=15)
    s.box(660, 280, 220, 50, "fun checkAnswer()", fill=C["purple_l"], stroke=C["purple"], size=15)
    s.arrow(658, 235, 342, 235, C["green_d"], "↓ 상태: 문제, 점수", size=14)
    s.arrow(342, 305, 658, 305, C["orange_d"], "↑ 이벤트: 정답 선택함", size=14, ly=18)
    s.box(300, 370, 400, 70, "화면을 돌려도(회전) ViewModel은 살아남아\n점수가 사라지지 않아요", fill=C["green_l"], stroke=C["green_d"], size=15, weight="bold")
    save(s, "viewmodel.svg")


def phone_quiz():
    s = Svg(300, 470, bg="#F8F9FA")
    px, py, pw, ph = s.phone(40, 15, 220, 440, title="수도 퀴즈")
    s.text(px + 16, py + 24, "문제 3 / 10", 12, C["gray"], "bold", "start")
    s.text(px + pw - 16, py + 24, "점수 20", 12, C["green_d"], "bold", "end")
    s.add(f'<rect x="{px+16}" y="{py+38}" width="{pw-32}" height="6" rx="3" fill="{C["gray_l"]}"/><rect x="{px+16}" y="{py+38}" width="{(pw-32)*0.3}" height="6" rx="3" fill="{C["green"]}"/>')
    s.text(px + pw/2, py + 100, "프랑스의 수도는?", 18, C["ink"], "bold")
    for i, t in enumerate(["런던", "파리", "로마", "베를린"]):
        sel = i == 1
        s.button(px + 20, py + 140 + i * 52, pw - 40, 40, t, fill=C["green_d"] if sel else C["green_d"], outline=not sel)
    save(s, "phone-quiz.svg")


def room_arch():
    s = Svg(1000, 470, bg="#F8F9FA")
    s.title("Room: 앱을 껐다 켜도 남아 있는 저장소", "앱 안의 작은 엑셀 파일(SQLite)을 Kotlin 코드로 편하게 다루게 해 줘요")
    blocks = [("UI", "TodoScreen", C["blue"], C["blue_l"]), ("ViewModel", "TodoViewModel", C["purple"], C["purple_l"]),
              ("DAO", "TodoDao\n@Insert @Query", C["orange_d"], C["orange_l"]), ("Database", "AppDatabase\n(Room)", C["green_d"], C["green_l"])]
    for i, (t, d, col, light) in enumerate(blocks):
        x = 40 + i * 240
        s.box(x, 100, 190, 100, t, sub=d.replace("\n", " "), fill=light, stroke=col, size=20)
        if i < 3:
            s.arrow(x + 192, 135, x + 238, 135, C["ink"], "")
            s.arrow(x + 238, 170, x + 192, 170, C["green_d"], "")
    s.text(500, 225, "→ 저장 요청 (addTodo)                         ← Flow로 목록이 바뀔 때마다 자동 전달", 14, C["gray"], "bold")
    # 테이블
    s.text(500, 265, "todo 테이블 (Entity)", 16, C["ink"], "bold")
    hdr = ["id", "title", "isDone"]
    data = [["1", "수학 숙제", "true"], ["2", "우유 사기", "false"], ["3", "앱 만들기 공부", "false"]]
    widths = [80, 260, 140]
    x0 = 260
    for r, row in enumerate([hdr] + data):
        x = x0
        for cidx, cell in enumerate(row):
            fill = C["green_d"] if r == 0 else (C["white"] if r % 2 else C["gray_l"])
            s.box(x, 285 + r * 40, widths[cidx], 40, cell, fill=fill, stroke=C["line"], size=14,
                  color=C["white"] if r == 0 else C["ink"], rx=0, weight="bold" if r == 0 else "normal", sw=1)
            x += widths[cidx]
    save(s, "room-arch.svg")


def phone_todo():
    s = Svg(300, 470, bg="#F8F9FA")
    px, py, pw, ph = s.phone(40, 15, 220, 440, title="할 일")
    s.box(px + 12, py + 14, pw - 70, 38, "", fill=C["white"], stroke=C["line"], rx=8)
    s.text(px + 22, py + 33, "새 할 일 입력", 12, C["gray"], "normal", "start")
    s.button(px + pw - 52, py + 14, 40, 38, "+")
    items = [("수학 숙제", True), ("우유 사기", False), ("앱 만들기 공부", False), ("운동 30분", False)]
    for i, (t, done) in enumerate(items):
        y = py + 70 + i * 50
        s.box(px + 12, y, pw - 24, 42, "", fill=C["white"], stroke=C["line"], rx=8, sw=1.5)
        s.add(f'<rect x="{px+22}" y="{y+12}" width="18" height="18" rx="4" fill="{C["green_d"] if done else "none"}" stroke="{C["green_d"]}" stroke-width="2"/>')
        if done:
            s.add(f'<path d="M{px+26},{y+21} l4,4 l7,-8" stroke="#fff" stroke-width="2.5" fill="none"/>')
        s.text(px + 50, y + 21, t, 13, C["gray"] if done else C["ink"], "normal", "start")
        if done:
            s.line(px + 50, y + 21, px + 112, y + 21, C["gray"], 1.5)
        s.text(px + pw - 30, y + 21, "×", 18, C["gray"], "bold")
    save(s, "phone-todo.svg")


def network_flow():
    s = Svg(1000, 460, bg="#F8F9FA")
    s.title("인터넷에서 날씨 가져오기: 주문하고 배달받기", "앱이 서버에 '요청'을 보내면 서버는 JSON이라는 글자 상자로 '응답'해요")
    s.box(40, 100, 200, 90, "앱 (ViewModel)", sub="viewModelScope.launch", fill=C["purple_l"], stroke=C["purple"], size=17)
    s.box(300, 100, 180, 90, "Retrofit", sub="주문서 작성 · 배달", fill=C["blue_l"], stroke=C["blue"], size=19)
    s.add('<ellipse cx="600" cy="145" rx="70" ry="45" fill="#E3F2FD" stroke="#90CAF9" stroke-width="2"/>')
    s.text(600, 145, "인터넷", 17, C["blue_d"], "bold")
    s.box(740, 100, 220, 90, "Open-Meteo 서버", sub="무료 날씨 API (키 불필요)", fill=C["orange_l"], stroke=C["orange"], size=17)
    s.arrow(240, 130, 298, 130, C["ink"])
    s.arrow(480, 130, 530, 130, C["ink"], "")
    s.arrow(670, 130, 738, 130, C["ink"])
    s.text(600, 210, "요청: GET /v1/forecast?latitude=37.57&longitude=126.98", 12, C["gray"], "bold")
    s.arrow(738, 165, 670, 165, C["green_d"])
    s.arrow(530, 165, 480, 165, C["green_d"])
    s.arrow(298, 165, 240, 165, C["green_d"])
    s.code(60, 230, 420, ["{", '  "current": {', '    "temperature_2m": 3.4,', '    "wind_speed_10m": 11.2,', '    "weather_code": 3', "  }", "}"], size=14, highlight={2: "#FFD54F", 3: "#FFD54F"})
    s.text(270, 425, "서버가 보내 준 JSON (글자)", 14, C["gray"], "bold")
    s.arrow(490, 320, 560, 320, C["green_d"])
    s.text(525, 300, "자동 변환", 12, C["green_d"], "bold")
    s.code(570, 240, 380, ["@Serializable", "data class Current(", "    @SerialName(\"temperature_2m\")", "    val temperature: Double,", "    ...", ")"], size=14, highlight={0: "#80CBC4"})
    s.text(760, 425, "Kotlin 객체로 변신 → 화면에 표시", 14, C["gray"], "bold")
    save(s, "network-flow.svg")


def phone_weather():
    s = Svg(300, 470, bg="#F8F9FA")
    px, py, pw, ph = s.phone(40, 15, 220, 440, title="")
    s.add(f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4FC3F7"/><stop offset="1" stop-color="#1565C0"/></linearGradient></defs>')
    s.add(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="14" fill="url(#sky)"/>')
    s.text(px + pw/2, py + 40, "서울", 22, C["white"], "bold")
    s.add(f'<g fill="#fff"><circle cx="{px+pw/2-22}" cy="{py+112}" r="20"/><circle cx="{px+pw/2+4}" cy="{py+100}" r="26"/><circle cx="{px+pw/2+28}" cy="{py+114}" r="18"/><rect x="{px+pw/2-42}" y="{py+112}" width="88" height="20" rx="10"/></g>')
    s.text(px + pw/2, py + 185, "3.4°", 54, C["white"], "bold")
    s.text(px + pw/2, py + 230, "흐림", 18, C["white"], "bold")
    s.add(f'<rect x="{px+18}" y="{py+265}" width="{pw-36}" height="60" rx="12" fill="#FFFFFF" fill-opacity="0.2" stroke="#FFFFFF" stroke-opacity="0.4"/>')
    s.text(px + pw/2 - 45, py + 285, "바람", 12, "#E3F2FD")
    s.text(px + pw/2 - 45, py + 307, "11 km/h", 14, C["white"], "bold")
    s.text(px + pw/2 + 45, py + 285, "습도", 12, "#E3F2FD")
    s.text(px + pw/2 + 45, py + 307, "62%", 14, C["white"], "bold")
    s.button(px + 50, py + 345, pw - 100, 34, "새로고침", fill=C["white"], color=C["blue_d"])
    save(s, "phone-weather.svg")


def theme_colors():
    s = Svg(1000, 400, bg="#F8F9FA")
    s.title("Material 3 테마: 색에 '역할' 이름을 붙여요", "버튼마다 색을 직접 칠하지 않고 colorScheme.primary처럼 역할로 부르면, 다크 모드도 자동!")
    roles = [("primary", "#006D3B", "주요 버튼"), ("onPrimary", "#FFFFFF", "primary 위 글자"), ("secondary", "#4F6354", "보조 요소"),
             ("surface", "#F6FBF3", "카드 · 배경"), ("error", "#BA1A1A", "오류 표시")]
    for i, (n, col, d) in enumerate(roles):
        x = 60 + i * 180
        s.add(f'<rect x="{x}" y="100" width="150" height="90" rx="12" fill="{col}" stroke="{C["line"]}" stroke-width="2"/>')
        s.text(x + 75, 215, n, 15, C["ink"], "bold", mono=True)
        s.text(x + 75, 240, d, 13, C["gray"])
    for k, (bg, fg, btn, name) in enumerate([("#F6FBF3", "#171D19", "#006D3B", "라이트 모드"), ("#0F1511", "#DEE4DE", "#7ADA9C", "다크 모드")]):
        x = 260 + k * 260
        s.add(f'<rect x="{x}" y="275" width="220" height="100" rx="14" fill="{bg}" stroke="{C["line"]}"/>')
        s.text(x + 110, 300, name, 14, fg, "bold")
        s.button(x + 50, 320, 120, 36, "저장하기", fill=btn, color=bg)
    save(s, "theme-colors.svg")


def release_flow():
    s = Svg(1000, 420, bg="#F8F9FA")
    s.title("만든 앱을 세상에 내보내는 두 가지 길")
    s.box(40, 90, 440, 300, "", fill=C["white"], stroke=C["blue"], sw=2.5)
    s.text(260, 118, "길 ① 내 폰·친구 폰에 바로 설치", 17, C["blue"], "bold")
    for i, t in enumerate(["휴대폰 설정 → 개발자 옵션 켜기", "USB 디버깅 켜고 케이블 연결", "기기 목록에서 내 폰 선택 → ▶ 실행", "또는 Build > Generate APKs → 파일 전달"]):
        s.circle(80, 165 + i * 55, 14, C["blue"], label=str(i + 1), size=13)
        s.text(105, 165 + i * 55, t, 15, C["ink"], "normal", "start")
    s.box(520, 90, 440, 300, "", fill=C["white"], stroke=C["green_d"], sw=2.5)
    s.text(740, 118, "길 ② Google Play 스토어에 출시", 17, C["green_d"], "bold")
    for i, t in enumerate(["Play Console 개발자 등록 (1회 등록비)", "Generate Signed App Bundle (.aab)", "스토어 정보 · 스크린샷 · 개인정보처리방침", "테스트 트랙 → 검토 → 출시"]):
        s.circle(560, 165 + i * 55, 14, C["green_d"], label=str(i + 1), size=13)
        s.text(585, 165 + i * 55, t, 15, C["ink"], "normal", "start")
    save(s, "release-flow.svg")


def logcat_debug():
    s = Svg(1000, 300, bg="#F8F9FA")
    s.title("오류가 나면 겁먹지 말고 3단계로!")
    steps = [("1. 빨간 글자 읽기", "Build 창이나 Logcat에서\n맨 위 첫 번째 오류 줄", C["red"], C["red_l"]),
             ("2. 줄 번호 클릭", "파란 링크(MainActivity.kt:42)를\n누르면 그 줄로 이동", C["blue"], C["blue_l"]),
             ("3. 검색하거나 묻기", "오류 문장을 복사해서\n부록 '자주 만나는 오류'와 비교", C["green_d"], C["green_l"])]
    for i, (t, d, col, light) in enumerate(steps):
        x = 40 + i * 320
        s.box(x, 90, 280, 60, t, fill=col, stroke=col, size=18, color=C["white"])
        s.box(x, 160, 280, 100, d, fill=light, stroke=col, size=14, weight="normal")
        if i < 2:
            s.arrow(x + 282, 120, x + 318, 120, C["gray"])
    save(s, "debug-steps.svg")


for fn in [cover, roadmap, build_flow, install_steps, studio_layout, new_project, project_tree, val_var, compose_tree,
           layouts, modifier_order, state_cycle, phone_counter, card_layout, tip_flow, lazy_list, nav_graph, viewmodel,
           phone_quiz, room_arch, phone_todo, network_flow, phone_weather, theme_colors, release_flow, logcat_debug]:
    fn()
