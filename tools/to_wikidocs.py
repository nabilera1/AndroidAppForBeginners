"""MkDocs 원고를 위키독스용 마크다운으로 바꾼다.

python3 tools/to_wikidocs.py docs wikidocs_out [page_ids.json]

- 알림 상자(!!!, ???)  -> 인용문(>)
- 탭(=== "제목")        -> 굵은 소제목 + 본문
- 코드 주석 표시 (1)!   -> 제거
- 코드 블록 title=...   -> 코드 위에 '파일: ...' 한 줄
- ++ctrl+r++            -> `Ctrl+R`
- 그림                  -> GitHub Pages 의 PNG 주소
- 맨 위 설정(---)       -> 제거. wikidocs: false 인 원고는 만들지 않음
- 내려받기 링크         -> GitHub Pages 주소
- 다른 장 링크           -> page_ids.json 이 있으면 위키독스 페이지 주소
"""
import json
import os
import re
import sys

SITE = "https://raw.githubusercontent.com/nabilera1/AndroidAppForBeginners/main/docs/images/png/"
ICON = {"tip": "💡", "info": "ℹ️", "note": "📝", "warning": "⚠️", "danger": "🚨", "success": "✅",
        "example": "📄", "abstract": "📋", "question": "❓"}
LABEL = {"tip": "팁", "info": "알아 두기", "note": "참고", "warning": "주의", "danger": "위험",
         "success": "실전 팁", "example": "예제", "abstract": "요약", "question": "질문"}


def keys(m):
    return "`" + "+".join(k.capitalize() if len(k) > 1 else k.upper() for k in m.group(1).split("+")) + "`"


def dedent(lines, n=4):
    return [ln[n:] if ln.startswith(" " * n) else ln.lstrip() if not ln.strip() else ln for ln in lines]


def take_block(lines, i):
    """i 다음부터 4칸 들여쓴 블록을 잘라 낸다."""
    body = []
    j = i + 1
    while j < len(lines) and (lines[j].startswith("    ") or not lines[j].strip()):
        body.append(lines[j])
        j += 1
    while body and not body[-1].strip():
        body.pop()
        j -= 1
    return dedent(body), j


def convert_lines(lines):
    out = []
    i = 0
    while i < len(lines):
        ln = lines[i]
        m = re.match(r'^(!!!|\?\?\?\+?)\s+(\w+)(?:\s+"([^"]*)")?\s*$', ln)
        t = re.match(r'^===\s+"([^"]*)"\s*$', ln)
        if m:
            kind = m.group(2)
            title = m.group(3) or LABEL.get(kind, "")
            body, j = take_block(lines, i)
            inner = convert_lines(body)
            if kind == "example":          # 긴 전체 코드는 인용문 없이 그대로
                out.append(f"#### {ICON['example']} {title}")
                out.append("")
                out.extend(inner)
                out.append("")
                i = j
                continue
            out.append(f"> {ICON.get(kind, '📌')} **{title}**")
            out.append(">")
            for b in inner:
                out.append("> " + b if b.strip() else ">")
            out.append("")
            i = j
            continue
        if t:
            body, j = take_block(lines, i)
            out.append(f"**▶ {t.group(1)}**")
            out.append("")
            out.extend(convert_lines(body))
            out.append("")
            i = j
            continue
        out.append(ln)
        i += 1
    return out


def convert(text, links):
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    text = re.sub(r"^(#+ .*?) *\{[^}\n]*\}$", r"\1", text, flags=re.M)      # 제목 뒤 { #id .class }
    # 목표 상자
    text = re.sub(r'<div class="goal-box" markdown>\s*\n\*\*(.+?)\*\*\s*\n(.*?)</div>',
                  lambda m: "> 🎯 **" + m.group(1) + "**\n>\n" + "\n".join("> " + l if l.strip() else ">" for l in m.group(2).strip().splitlines()),
                  text, flags=re.S)
    text = re.sub(r'<div class="app-gallery[^"]*" markdown>\n(.*?)</div>', r"\1", text, flags=re.S)
    lines = convert_lines(text.splitlines())
    text = "\n".join(lines)
    # 코드 블록 제목·강조줄
    def fence(m):
        indent, lang, attrs = m.group(1), m.group(2), m.group(3) or ""
        tm = re.search(r'title="([^"]+)"', attrs)
        head = f"{indent}📄 `{tm.group(1)}`\n\n" if tm else ""
        return f"{head}{indent}```{lang}"
    text = re.sub(r'^([ >]*)```(\w+)([^\n]*)$', fence, text, flags=re.M)
    # 코드 주석 마커
    text = re.sub(r"[ \t]*(//|#|<!--)[ \t]*\(\d+\)![ \t]*(-->)?", "", text)
    text = re.sub(r"\+\+([a-z0-9+]+)\+\+", keys, text)
    text = re.sub(r"(?<=\))\{ *[.\w][^}\n]*\}", "", text)                       # 그림·링크 뒤 { width=... .class }
    text = re.sub(r"\]\(downloads/", "](https://nabilera1.github.io/AndroidAppForBeginners/downloads/", text)
    text = re.sub(r"\]\(#part-\d+\)", lambda m: "](https://nabilera1.github.io/AndroidAppForBeginners/a4-parts/" + m.group(0)[2:], text)
    text = re.sub(r"\]\(images/([\w-]+)\.svg\)", lambda m: f"]({SITE}{m.group(1)}.png)", text)

    def link(m):
        label, target, anchor = m.group(1), m.group(2), m.group(3) or ""
        if target in links:
            return f"[{label}](https://wikidocs.net/{links[target]})"
        return f"[{label}](https://nabilera1.github.io/AndroidAppForBeginners/{target[:-3]}/{anchor})"
    text = re.sub(r"\[((?:[^\[\]]|\[[^\]]*\])+)\]\(([\w-]+\.md)(#[^)]*)?\)", link, text)
    text = text.replace(" (펼쳐 보기)", "")
    # 첫 줄 제목은 위키독스 페이지 제목과 겹치므로 제거
    text = re.sub(r"^# .*\n+", "", text, count=1)
    return text.strip() + "\n"


def main():
    src, dst = sys.argv[1], sys.argv[2]
    links = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
    os.makedirs(dst, exist_ok=True)
    for name in sorted(os.listdir(src)):
        if not name.endswith(".md"):
            continue
        with open(os.path.join(src, name), encoding="utf-8") as f:
            src_text = f.read()
        if re.match(r"---\n(?:.*\n)*?wikidocs: false\n", src_text):
            continue
        out = convert(src_text, links)
        with open(os.path.join(dst, name), "w", encoding="utf-8") as f:
            f.write(out)
        print("wrote", name, len(out))


if __name__ == "__main__":
    main()
