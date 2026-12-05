#!/usr/bin/env python3
"""从 chapters/*.md 构建《一本书入门和精通 WorkBuddy》出版级 PDF。

用法：
    python3 tools/build_book.py

产出：
    book/一本书入门和精通WorkBuddy.pdf

依赖：playwright（Chrome channel）、Pillow（仅用于封面生成，可选）
"""
from __future__ import annotations

import html
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CH = ROOT / "chapters"
FIG = ROOT / "assets" / "figures"
OUT_HTML = ROOT / "book" / "_build.html"
OUT_PDF = ROOT / "book" / "一本书入门和精通WorkBuddy.pdf"

# 章节顺序（按文件名排序即可，此处显式声明便于维护）
ORDER = sorted(p.name for p in CH.glob("*.md"))

# 图注 → 图片文件映射。图注在章节正文里以「图 X-Y ...」独立成行出现。
FIGMAP = {
    "图 0-1": "fig-0-1.png",
    "图 1-1": "fig-1-1.jpg",
    "图 1-2": "fig-1-2.png",
    "图 1-3": "fig-1-3.png",
    "图 1-4": "fig-1-4.png",
    "图 4-1": "fig-4-1.png",
    "图 4-2": "fig-4-2.jpg",
    "图 5-1": "fig-5-1.png",
    "图 5-2": "fig-5-2.jpg",
    "图 5-3": "fig-5-3.png",
    "图 5-4": "fig-5-4.png",
    "图 5-5": "fig-5-5.png",
    "图 6-1": "fig-6-1.png",
    "图 6-2": "fig-6-2.png",
    "图 6-3": "fig-6-3.png",
    "图 6-4": "fig-6-4.png",
    "图 6-5": "fig-6-5.png",
    "图 6-6": "fig-6-6.png",
    "图 7-1": "fig-7-1.jpg",
    "图 7-2": "fig-7-2.png",
    "图 9-1": "fig-9-1.png",
    "图 11-1": "fig-11-1.png",
    "图 12-1": "fig-12-1.png",
    "图 12-2": "fig-12-2.png",
}

PART2_START = "12-第11章"  # 第二部分从第 11 章开始


def inline(text: str) -> str:
    text = html.escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"`(.+?)`", r"<code>\1</code>", text)
    # URL 单独包一层，避免长链接把同行中文按字符拉伸
    text = re.sub(r"(https?://[^\s<)]+)", r'<span class="url">\1</span>', text)
    return text


def figure_html(caption: str) -> str | None:
    """根据图注编号插入对应图片。"""
    for key, fname in FIGMAP.items():
        if caption.startswith(key):
            path = FIG / fname
            if not path.exists():
                print(f"  [warn] 缺图 {fname}", file=sys.stderr)
                return None
            uri = path.resolve().as_uri()
            return (
                f'<figure><img src="{uri}" alt="{html.escape(caption)}">'
                f"<figcaption>{html.escape(caption)}</figcaption></figure>"
            )
    return None


def render_chapter(path: Path) -> str:
    """渲染单章。

    源稿由 PDF 提取而来，段落被硬换行和空行打散，标题与正文交替出现。
    处理策略：
    - 连续非空正文行合并成一段
    - 空行只是提取痕迹，不作为段落边界（除非前一行是完整句结尾且后一行是标题）
    - 中文序号（一/二/三）转小标题
    """
    raw = path.read_text(encoding="utf-8").splitlines()

    def is_block_start(s: str) -> bool:
        return (
            s.startswith(("#", ">", "|", "```"))
            or bool(re.match(r"^图 \d+-\d+", s))
            or bool(re.match(r"^[-*+•]\s+", s))
            or bool(re.match(r"^\d+[.)、]\s+", s))
            or bool(re.match(r"^第[一二三四五六七八九十]+[章节部分]", s))
            or bool(re.fullmatch(r"[一二三四五六七八九十]+", s))
        )

    # 第一步：把空行和 --- 全部视为分隔，但记录"段落组"
    groups: list[list[str]] = []
    cur: list[str] = []
    for raw_line in raw:
        line = raw_line.strip()
        if not line or line == "---":
            if cur:
                groups.append(cur)
                cur = []
            continue
        if line.startswith("> 摘自开源电子书"):
            continue
        if is_block_start(line):
            if cur:
                groups.append(cur)
                cur = []
            groups.append([line])
            continue
        cur.append(line)
    if cur:
        groups.append(cur)

    # 第二步：组合并。源稿由 PDF 提取，句子常被空行/--- 打断，
    # 上一组不以句末标点结尾时，与下一组拼接成完整句。
    merged: list[str] = []
    SENT_END = ("。", "？", "！", "：", "；", "”", "」", "）")
    for g in groups:
        text = "".join(g)
        if merged and not is_block_start(g[0]) and not is_block_start(merged[-1]):
            prev = merged[-1]
            if not prev.endswith(SENT_END):
                merged[-1] = prev + text
                continue
        merged.append(text)

    # 第三步：渲染
    out: list[str] = []
    list_kind = None
    i = 0
    while i < len(merged):
        line = merged[i].strip()
        if not line:
            i += 1
            continue
        if line.startswith("|"):
            if list_kind:
                out.append(f"</{list_kind}>")
                list_kind = None
            rows = []
            while i < len(merged) and merged[i].strip().startswith("|"):
                cells = [c.strip() for c in merged[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{3,}:?", c or "-") for c in cells):
                    rows.append(cells)
                i += 1
            if rows:
                out.append("<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in rows[0]) + "</tr></thead><tbody>")
                for row in rows[1:]:
                    out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in row) + "</tr>")
                out.append("</tbody></table>")
            continue
        if line.startswith("# "):
            out.append(f'<h1 class="chapter">{inline(line[2:].strip())}</h1>')
            i += 1
            continue
        if line.startswith("## "):
            out.append(f"<h2>{inline(line[3:].strip())}</h2>")
            i += 1
            continue
        if line.startswith("### "):
            out.append(f"<h3>{inline(line[4:].strip())}</h3>")
            i += 1
            continue
        if line.startswith("> "):
            out.append(f"<blockquote>{inline(line[2:].strip())}</blockquote>")
            i += 1
            continue
        if re.fullmatch(r"[一二三四五六七八九十]+", line):
            out.append(f"<h2>{inline(line)}</h2>")
            i += 1
            continue
        if re.match(r"^图 \d+-\d+", line):
            fig = figure_html(line)
            if fig:
                out.append(fig)
            i += 1
            continue
        b = re.match(r"[-*+•]\s+(.+)", line)
        n = re.match(r"\d+[.)、]\s+(.+)", line)
        if b or n:
            kind = "ul" if b else "ol"
            if list_kind != kind:
                if list_kind:
                    out.append(f"</{list_kind}>")
                out.append(f"<{kind}>")
                list_kind = kind
            out.append(f"<li>{inline((b or n).group(1))}</li>")
            i += 1
            continue
        if list_kind:
            out.append(f"</{list_kind}>")
            list_kind = None
        out.append(f"<p>{inline(line.strip('*'))}</p>")
        i += 1
    if list_kind:
        out.append(f"</{list_kind}>")
    return "\n".join(out)


def chapter_title(path: Path) -> str:
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return path.stem


def build_toc() -> str:
    items = []
    for name in ORDER:
        p = CH / name
        title = chapter_title(p)
        num = name.split("-")[0]
        items.append(f'<li><span class="no">{num}</span><span class="tt">{html.escape(title)}</span></li>')
    return "\n".join(items)


CSS = """
@page { size: A4; margin: 20mm 19mm 18mm 19mm;
  @top-left { content: "WORKBUDDY 实战"; color:#8B1A1A; font-size:8pt; letter-spacing:.1em }
  @top-right { content: "一本书入门和精通 WorkBuddy"; color:#9AA5B1; font-size:8pt }
  @bottom-center { content: counter(page); color:#8B1A1A; font-size:8.5pt } }
@page cover { margin:0; @top-left{content:none} @top-right{content:none} @bottom-center{content:none} }
* { box-sizing:border-box }
body { margin:0; color:#172334; font-family:"Hiragino Sans GB","PingFang SC","Heiti SC",sans-serif;
  font-size:10.5pt; line-height:1.75; text-align:justify; -webkit-print-color-adjust:exact; print-color-adjust:exact }
.cover { page:cover; page-break-after:always; height:297mm; display:flex; align-items:center; justify-content:center; background:#fff }
.cover img { width:190mm; height:auto; display:block }
.front { page-break-after:always }
h1.chapter { page-break-before:always; color:#A60000; font-size:20pt; line-height:1.3;
  padding-bottom:5mm; border-bottom:2px solid #C89B3C; margin:0 0 8mm }
h2 { color:#A60000; font-size:14.5pt; line-height:1.35; margin:9mm 0 3mm; break-after:avoid }
h3 { color:#6F1111; font-size:12pt; line-height:1.35; margin:6mm 0 2mm; break-after:avoid }
p { margin:0 0 4mm; orphans:3; widows:3 }
strong { color:#0B2545 }
code { background:#F8EEEE; color:#6F1111; border-radius:3px; padding:1px 4px;
  font-family:Menlo,"Hiragino Sans GB",monospace; font-size:9pt }
a { color:#A60000; text-decoration:none; overflow-wrap:anywhere }
.url { color:#A60000; overflow-wrap:anywhere; word-break:break-all; font-size:8.6pt }
blockquote { margin:5mm 0; padding:4mm 5mm; background:#F4F6F9; border-left:4px solid #B88A20;
  color:#0B2545; break-inside:avoid }
ul,ol { margin:2mm 0 5mm 7mm; padding-left:5mm }
li { margin:0 0 2mm }
table { width:100%; border-collapse:collapse; table-layout:fixed; margin:5mm 0; font-size:8.5pt }
thead { display:table-header-group }
tr { break-inside:avoid }
th,td { border:.6px solid #CBD5E0; padding:2.2mm; vertical-align:top; overflow-wrap:anywhere }
th { background:#F4F6F9; color:#0B2545; text-align:left }
figure { margin:7mm 0 6mm; break-inside:avoid; text-align:center }
figure img { max-width:100%; max-height:190mm; object-fit:contain; border:1px solid #E3E8EF; border-radius:4px }
figcaption { margin-top:2.5mm; color:#66788A; font-size:8.2pt; line-height:1.45; text-align:center }
.front h1 { color:#0B2545; font-size:22pt; border-bottom:2px solid #B88A20; padding-bottom:3mm; margin:0 0 6mm }
.notice { padding:5mm; background:#F4F6F9; border-left:4px solid #B88A20; margin:5mm 0 8mm; font-size:9.5pt }
.toc { list-style:none; padding:0; margin:0; columns:2; column-gap:12mm; font-size:9.2pt; line-height:1.5 }
.toc li { break-inside:avoid; margin-bottom:2.6mm; display:flex; gap:3mm; align-items:baseline }
.toc .no { color:#A60000; font-weight:500; min-width:7mm; font-family:Menlo,monospace; font-size:8.5pt }
.toc .tt { color:#172334 }
.part { color:#A60000; font-size:11pt; margin:6mm 0 3mm; padding-bottom:1.5mm; border-bottom:1px solid #E3E8EF; break-after:avoid }
.meta { color:#66788A; font-size:9pt; margin:0 0 2mm }
"""


def build_html() -> str:
    cover = (ROOT / "assets" / "figures" / "cover.png")
    cover_uri = cover.resolve().as_uri() if cover.exists() else ""
    cover_html = f'<section class="cover"><img src="{cover_uri}" alt="书封"></section>' if cover_uri else ""

    bodies = []
    for name in ORDER:
        p = CH / name
        if name.startswith(PART2_START):
            bodies.append('<div class="part">PART 02　进阶方法与工具库</div>')
        bodies.append(render_chapter(p))

    return f"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<title>一本书入门和精通 WorkBuddy</title><style>{CSS}</style></head><body>
{cover_html}
<section class="front">
<h1>出版说明</h1>
<p class="meta">书名：《一本书入门和精通 WorkBuddy》</p>
<p class="meta">副标题：一人公司的最佳入门级实战手册</p>
<p class="meta">作者：袁六伟</p>
<p class="meta">版本：出版修订版 v2.1（2026 年 12 月）</p>
<div class="notice">本书根据腾讯官方文档、公开 GitHub 项目与 WorkBuddy Mac 客户端实际界面编写。
产品界面、模型、套餐、价格与规则会持续变化，实际使用时请以官方最新页面为准。
书中涉及收入、节省比例和行业结果的内容不构成效果承诺。</div>
<h1>全书目录</h1>
<ol class="toc">{build_toc()}</ol>
</section>
{''.join(bodies)}
</body></html>"""


def render_pdf() -> None:
    OUT_HTML.parent.mkdir(parents=True, exist_ok=True)
    OUT_HTML.write_text(build_html(), encoding="utf-8")
    print("HTML ->", OUT_HTML)

    # playwright 可能不在本仓库 node_modules，依次探测可用安装
    candidates = [
        ROOT / "node_modules" / "playwright",
        Path.home() / "huixin-hot-monitor/server/node_modules/playwright",
        Path.home() / ".gemini/antigravity/scratch/hxbaokuan-web/node_modules/playwright",
    ]
    pw = next((c for c in candidates if c.exists()), None)
    if pw is None:
        raise SystemExit("未找到 playwright，请先 npm i playwright 或设置 PLAYWRIGHT_PATH")

    js = f"""
const {{ chromium }} = require({str(pw)!r});
(async () => {{
  const b = await chromium.launch({{ channel: 'chrome' }});
  const p = await b.newPage();
  await p.goto({OUT_HTML.resolve().as_uri()!r}, {{ waitUntil: 'networkidle' }});
  await p.pdf({{ path: {str(OUT_PDF)!r}, format: 'A4', printBackground: true,
    margin: {{ top: '20mm', bottom: '18mm', left: '19mm', right: '19mm' }} }});
  await b.close();
}})();
"""
    script = ROOT / "book" / "_render.cjs"
    script.write_text(js, encoding="utf-8")
    import os
    env = {k: v for k, v in os.environ.items() if k != "NODE_OPTIONS"}
    r = subprocess.run(["node", str(script)], capture_output=True, text=True, env=env)
    if r.returncode != 0:
        print(r.stdout[-2000:])
        print(r.stderr[-3000:], file=sys.stderr)
        raise SystemExit("PDF 渲染失败")
    script.unlink(missing_ok=True)
    print("PDF  ->", OUT_PDF, f"({OUT_PDF.stat().st_size/1024/1024:.1f} MB)")


if __name__ == "__main__":
    render_pdf()
