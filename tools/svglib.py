"""작은 SVG 그리기 도우미. 교재의 모든 그림이 같은 색과 글꼴을 쓰도록 모아 둔다."""
from html import escape

FONT = "NanumSquareRound, 'Nanum Gothic', 'Malgun Gothic', 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif"
MONO = "'Nanum Gothic Coding', D2Coding, Consolas, 'Courier New', monospace"

C = {
    "green": "#3DDC84", "green_d": "#0F9D58", "green_l": "#E6F9EE",
    "blue": "#4285F4", "blue_d": "#1A56C4", "blue_l": "#E8F0FE",
    "orange": "#F9AB00", "orange_d": "#B26A00", "orange_l": "#FEF4D9",
    "red": "#EA4335", "red_l": "#FCE8E6",
    "purple": "#8E44AD", "purple_l": "#F3E8FA",
    "ink": "#202124", "gray": "#5F6368", "gray_l": "#F1F3F4", "line": "#DADCE0",
    "white": "#FFFFFF",
}


class Svg:
    def __init__(self, w, h, bg=C["white"]):
        self.w, self.h = w, h
        self.parts = []
        self.parts.append(
            f'<rect x="0" y="0" width="{w}" height="{h}" rx="16" fill="{bg}"/>')

    def add(self, s):
        self.parts.append(s)
        return self

    def text(self, x, y, s, size=16, color=C["ink"], weight="normal", anchor="middle", mono=False, italic=False):
        fam = MONO if mono else FONT
        st = ' font-style="italic"' if italic else ""
        lines = str(s).split("\n")
        lh = size * 1.35
        y0 = y - (len(lines) - 1) * lh / 2
        out = []
        for i, ln in enumerate(lines):
            out.append(
                f'<text x="{x}" y="{y0 + i*lh:.1f}" font-family="{fam}" font-size="{size}" '
                f'fill="{color}" font-weight="{weight}" text-anchor="{anchor}" dominant-baseline="middle" xml:space="preserve"{st}>'
                f'{escape(ln)}</text>')
        return self.add("".join(out))

    def box(self, x, y, w, h, label="", fill=C["blue_l"], stroke=C["blue"], size=16, color=C["ink"],
            rx=12, weight="bold", sub=None, sub_size=13, dash=False, sw=2):
        d = ' stroke-dasharray="6 5"' if dash else ""
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
        if label:
            if sub:
                self.text(x + w/2, y + h/2 - sub_size*0.75, label, size, color, weight)
                self.text(x + w/2, y + h/2 + size*0.75, sub, sub_size, C["gray"])
            else:
                self.text(x + w/2, y + h/2, label, size, color, weight)
        return self

    def circle(self, cx, cy, r, fill, stroke=None, label="", size=16, color=C["white"], weight="bold"):
        s = f' stroke="{stroke}" stroke-width="2"' if stroke else ""
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"{s}/>')
        if label:
            self.text(cx, cy, label, size, color, weight)
        return self

    def arrow(self, x1, y1, x2, y2, color=C["gray"], label="", size=13, sw=2.5, dash=False, curve=0, lx=0, ly=-12):
        mid = f"m{abs(hash((x1, y1, x2, y2, color))) % 10**8}"
        self.add(f'<defs><marker id="{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                 f'<path d="M0,0 L10,5 L0,10 z" fill="{color}"/></marker></defs>')
        d = ' stroke-dasharray="6 5"' if dash else ""
        if curve:
            cx, cy = (x1 + x2) / 2, (y1 + y2) / 2 + curve
            path = f"M{x1},{y1} Q{cx},{cy} {x2},{y2}"
        else:
            cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
            path = f"M{x1},{y1} L{x2},{y2}"
        self.add(f'<path d="{path}" fill="none" stroke="{color}" stroke-width="{sw}" marker-end="url(#{mid})"{d}/>')
        if label:
            ty = cy + ly if not curve else (y1 + y2) / 2 + curve / 2 + ly
            self.text(cx + lx, ty, label, size, color, "bold")
        return self

    def line(self, x1, y1, x2, y2, color=C["line"], sw=2, dash=False):
        d = ' stroke-dasharray="5 5"' if dash else ""
        return self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}"{d}/>')

    def title(self, s, sub=None):
        self.text(self.w/2, 34, s, 22, C["ink"], "bold")
        if sub:
            self.text(self.w/2, 62, sub, 14, C["gray"])
        return self

    def phone(self, x, y, w=220, h=440, title="앱", bar=C["green_d"]):
        """휴대폰 틀을 그리고 화면 안쪽 영역 (x, y, w, h)을 돌려준다."""
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="28" fill="#2B2B2E"/>')
        sx, sy, sw_, sh = x + 10, y + 14, w - 20, h - 28
        self.add(f'<rect x="{sx}" y="{sy}" width="{sw_}" height="{sh}" rx="18" fill="#FBFDF8"/>')
        self.add(f'<circle cx="{x + w/2}" cy="{sy + 10}" r="4" fill="#2B2B2E"/>')
        # 상태바 + 앱바
        self.text(sx + 18, sy + 11, "9:41", 10, C["gray"], "bold", "start")
        self.add(f'<rect x="{sx+sw_-34}" y="{sy+7}" width="7" height="8" rx="1" fill="{C["gray"]}"/><rect x="{sx+sw_-24}" y="{sy+6}" width="12" height="10" rx="2" fill="{C["gray"]}"/>')
        if title:
            self.add(f'<rect x="{sx}" y="{sy + 22}" width="{sw_}" height="40" fill="{bar}"/>')
            self.text(sx + 16, sy + 42, title, 15, C["white"], "bold", "start")
            return sx, sy + 62, sw_, sh - 62
        return sx, sy + 22, sw_, sh - 22

    def button(self, x, y, w, h, label, fill=C["green_d"], color=C["white"], size=14, outline=False):
        if outline:
            self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="none" stroke="{fill}" stroke-width="2"/>')
            self.text(x + w/2, y + h/2, label, size, fill, "bold")
        else:
            self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{fill}"/>')
            self.text(x + w/2, y + h/2, label, size, color, "bold")
        return self

    def code(self, x, y, w, lines, size=13, bg="#263238", color="#ECEFF1", lh=1.55, pad=14, highlight=None):
        h = pad * 2 + len(lines) * size * lh
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h:.0f}" rx="10" fill="{bg}"/>')
        for i, ln in enumerate(lines):
            col = color
            if highlight and i in highlight:
                col = highlight[i]
            self.text(x + pad, y + pad + size*lh*(i + 0.5), ln, size, col, "normal", "start", mono=True)
        return h

    def save(self, path):
        body = "\n".join(self.parts)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
               f'width="{self.w}" height="{self.h}" role="img">\n{body}\n</svg>\n')
        with open(path, "w", encoding="utf-8") as f:
            f.write(svg)
