"""MkDocs 가 사이트를 만들 때, 각 장의 코드를 모아 내려받기 파일(zip)을 만든다.

원고가 곧 원본이다. 코드 상자의 첫 줄이 `package com.example...` 이면 그 상자를 파일 하나로 보고 담는다.
파일 이름은 상자의 title="..." 을 쓰고, 없으면 MainActivity.kt 로 한다. 그래서 원고만 고치면 zip 도 함께 바뀐다.
"""
import io
import re
import textwrap
import zipfile
from pathlib import Path

from mkdocs.structure.files import File

RES = Path(__file__).parent / "res"
# 장: (프로젝트 이름, 다른 장에서 가져올 파일, 아이콘)
CHAPTERS = {
    "08-counter": ("Counter", [], []),
    "09-business-card": ("BusinessCard", [], ["ic_call", "ic_share", "ic_mail"]),
    "10-tip-calculator": ("TipCalculator", [], []),
    "11-list": ("Places", [], []),
    "12-navigation": ("Places", [("11-list", "Place.kt")], ["ic_arrow_back"]),
    "13-viewmodel-quiz": ("Quiz", [], []),
    "14-room-todo": ("Todo", [], []),
    "15-network-weather": ("Weather", [], []),
}
FENCE = re.compile(r"^( *)```(kotlin|toml)([^\n]*)\n(.*?)^\1```", re.S | re.M)


def blocks(text):
    for m in FENCE.finditer(text):
        title = re.search(r'title="([^"]+)"', m[3])
        body = textwrap.dedent(m[4]) if m[1] else m[4]
        yield m[2], title[1] if title else "", re.sub(r"[ \t]*//[ \t]*\(\d+\)!", "", body)


def sources(text):
    """{파일 이름: 내용}"""
    return {(t or "MainActivity.kt").split("/")[-1]: b for lang, t, b in blocks(text) if lang == "kotlin" and b.startswith("package ")}


def make_zip(name, docs):
    project, borrow, icons = CHAPTERS[name]
    text = (docs / f"{name}.md").read_text(encoding="utf-8")
    files = {f: sources((docs / f"{ch}.md").read_text(encoding="utf-8"))[f] for ch, f in borrow} | sources(text)
    package = "com.example." + project.lower()
    libs = [(t, b) for lang, t, b in blocks(text) if "libs.versions" in t or t.startswith(("build.gradle", "app/build.gradle"))]
    lines = [f"왕초보를 위한 안드로이드 스튜디오로 나만의 앱 만들기 - {int(name[:2])}장 코드", "",
             f"1. 안드로이드 스튜디오에서 New Project > Empty Activity 를 고르고 이름을 {project} 로 만듭니다.",
             f"   Package name 이 {package} 인지 확인하세요."]
    if name == "12-navigation":
        lines[2:4] = ["1. 11장에서 만든 Places 프로젝트를 엽니다. 없다면 Empty Activity 로 새로 만듭니다."]
    step = 2
    if libs:
        lines += [f"{step}. 맨 아래의 '추가할 라이브러리'를 책대로 넣고 Sync Now 를 누릅니다."]; step += 1
    if name.startswith("15"):
        lines += [f'{step}. AndroidManifest.xml 의 <application 위에 이 줄을 넣습니다.', '   <uses-permission android:name="android.permission.INTERNET" />']; step += 1
    lines += [f"{step}. 이 압축 파일의 app 폴더를 프로젝트 폴더의 app 폴더에 겹쳐 넣습니다. 같은 이름은 덮어씁니다.",
              f"{step + 1}. 실행 단추를 누릅니다. 빨간 글자가 남으면 부록 A 를 보세요.", "",
              "ui/theme 폴더는 지우지 마세요. 프로젝트를 만들 때 생긴 것을 그대로 씁니다."]
    if icons:
        lines += ["아이콘은 구글 머티리얼 아이콘이며 Apache License 2.0 을 따릅니다."]
    for t, b in libs:
        lines += ["", f"[추가할 라이브러리] {t}", b.rstrip()]
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        def put(path, content):                      # 날짜를 고정해 내용이 같으면 파일도 같게
            z.writestr(zipfile.ZipInfo(path, (2026, 1, 1, 0, 0, 0)), content, zipfile.ZIP_DEFLATED)
        put("먼저 읽어 주세요.txt", "\ufeff" + "\r\n".join("\n".join(lines).split("\n")) + "\r\n")
        for f, body in files.items():
            put("app/src/main/java/" + re.match(r"package ([\w.]+)", body)[1].replace(".", "/") + "/" + f, body)
        for i in icons:
            put(f"app/src/main/res/drawable/{i}.xml", (RES / f"{i}.xml").read_text(encoding="utf-8"))
    return out.getvalue()


def on_files(files, config):
    for name in CHAPTERS:
        files.append(File.generated(config, f"downloads/{name}.zip", content=make_zip(name, Path(config.docs_dir))))
    return files
