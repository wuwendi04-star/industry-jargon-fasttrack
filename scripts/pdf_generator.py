#!/usr/bin/env python3
"""
行业黑话速通报告 Markdown → PDF 转换脚本 (WeasyPrint版)
用法: python pdf_generator.py input.md output.pdf [--title "报告标题"] [--author "作者"] [--no-html] [--html-only]

依赖: pip install weasyprint markdown --break-system-packages
"""

import sys
import os
import re
import argparse
import markdown

# ── CSS 样式（杂志编辑风）──
CSS_TEMPLATE = """
/* ═══════════════════════════════════════════
   行业黑话速通报告 · 杂志编辑风排版
   双色调：深墨 #1a1a2e + 暖琥珀 #c87d3a
   ═══════════════════════════════════════════ */

/* ── 页面 ── */
@page {
    size: A4;
    margin: 22mm 18mm 20mm 18mm;

    @top-left {
        content: "HEADER_TEXT";
        font-family: "Droid Sans Fallback", Helvetica, Arial, sans-serif;
        font-size: 7pt;
        color: #999;
        letter-spacing: 0.5pt;
    }
    @top-right {
        content: "行业黑话速通";
        font-family: "Droid Sans Fallback", Helvetica, Arial, sans-serif;
        font-size: 7pt;
        color: #c87d3a;
        letter-spacing: 0.5pt;
    }

    @bottom-right {
        content: counter(page);
        font-family: "Droid Sans Fallback", Helvetica, Arial, sans-serif;
        font-size: 8pt;
        color: #666;
    }
    @bottom-left {
        content: "═════════════";
        font-size: 6pt;
        color: #e0d5c8;
        letter-spacing: 1pt;
    }
}

@page :first {
    @top-left { content: none; }
    @top-right { content: none; }
    @bottom-left { content: none; }
    @bottom-right { content: none; }
}

/* ── 基础排版 ── */
body {
    font-family: "Droid Sans Fallback", "PingFang SC", "Microsoft YaHei", Helvetica, Arial, sans-serif;
    font-size: 10pt;
    line-height: 1.85;
    color: #333;
    text-align: justify;
    orphans: 3;
    widows: 3;
}

/* ═══════ 封面（无负margin，PDF和浏览器通用） ═══════ */
.cover {
    page-break-after: always;
    position: relative;
    margin: 0;
    padding: 14mm 18mm 10mm 18mm;
    min-height: 240mm;
    background: #1a1a2e;
    color: #fff;
    overflow: hidden;
    box-sizing: border-box;
}
/* 右侧橙色装饰条 — 用 border-right 而非伪元素，避免溢出 */
.cover {
    border-right: 6mm solid #c87d3a;
}
.cover-badge {
    font-size: 7.5pt;
    color: #c87d3a;
    letter-spacing: 2pt;
    font-weight: 600;
    margin-bottom: 20mm;
}
.cover-title-block {
    margin-top: 30mm;
}
.cover h1 {
    font-size: 30pt;
    color: #fff;
    font-weight: 800;
    margin: 0 0 5mm 0;
    letter-spacing: 1pt;
    line-height: 1.3;
    border: none;
    page-break-before: avoid;
    background: none;
}
.cover h1::after {
    display: none;
}
.cover .subtitle {
    font-size: 11pt;
    color: #c87d3a;
    letter-spacing: 3pt;
    font-weight: 400;
    margin-bottom: 4mm;
    text-transform: uppercase;
}
.cover-accent-bar {
    width: 40mm;
    height: 1mm;
    background: #c87d3a;
    margin: 8mm 0 0 0;
}
.cover .meta {
    font-size: 9.5pt;
    color: #8890a4;
    margin-bottom: 3mm;
}
.cover .divider {
    display: none;
}
.cover-footer {
    margin-top: auto;
    padding-top: 40mm;
    text-align: right;
}
.cover-footer .meta {
    font-size: 9pt;
    color: #6b7280;
}

/* ═══════ 一级标题 — 章节页（无负margin） ═══════ */
h1 {
    font-size: 22pt;
    color: #1a1a2e;
    margin-top: 16mm;
    margin-bottom: 6mm;
    padding: 8mm 8mm 6mm 8mm;
    border-bottom: none;
    border-left: 5mm solid #c87d3a;
    page-break-before: always;
    font-weight: 800;
    line-height: 1.35;
    letter-spacing: 0.5pt;
    background: linear-gradient(to right, #faf6f0 0%, #fff 60%);
}
h1::after {
    content: "";
    display: block;
    width: 30mm;
    height: 0.8mm;
    background: #c87d3a;
    margin-top: 4mm;
}

/* ═══════ 二级标题 — 侧边色条 ═══════ */
h2 {
    font-size: 14pt;
    color: #1a1a2e;
    margin-top: 10mm;
    margin-bottom: 4mm;
    padding: 2mm 0 2mm 4mm;
    border-left: 3mm solid #c87d3a;
    font-weight: 700;
    letter-spacing: 0.3pt;
}

/* ═══════ 三级标题 ═══════ */
h3 {
    font-size: 11.5pt;
    color: #2a2a3e;
    margin-top: 6mm;
    margin-bottom: 3mm;
    padding-left: 4mm;
    border-left: 1.5mm solid #ddd0c0;
    font-weight: 600;
}

h4 {
    font-size: 10.5pt;
    color: #6b5b4e;
    margin-top: 4mm;
    margin-bottom: 2mm;
    font-weight: 600;
}

/* ── 段落 ── */
p {
    margin-top: 1.5mm;
    margin-bottom: 1.5mm;
}

/* ── 引用块 — 信息框 ── */
blockquote {
    margin: 5mm 0;
    padding: 4mm 5mm 4mm 6mm;
    background: #faf6f0;
    border-left: 3mm solid #c87d3a;
    border-radius: 0 3pt 3pt 0;
    color: #555;
    font-size: 9.5pt;
    line-height: 1.7;
}
blockquote p {
    margin: 1mm 0;
}

/* ── 粗体 ── */
strong, b {
    font-weight: 700;
    color: #1a1a2e;
}

/* ── 代码块（ASCII 图 / 流程图）── */
pre {
    background: #1a1a2e;
    border-left: 4mm solid #c87d3a;
    border-radius: 3pt;
    padding: 5mm 6mm;
    margin: 5mm 0;
    overflow-x: auto;
    box-shadow: 2pt 2pt 6pt rgba(0,0,0,0.12);
    line-height: 1.55;
}
pre code {
    font-family: "Courier New", "Source Code Pro", Consolas, monospace;
    color: #e8dcc8;
    background: transparent;
    padding: 0;
    font-size: 8.5pt;
    letter-spacing: 0.2pt;
    border-radius: 0;
}

/* ── 行内代码 ── */
code {
    font-family: "Courier New", Courier, monospace;
    background: #f5f0e8;
    color: #8b5e3c;
    padding: 0.5mm 2mm;
    border-radius: 2pt;
    font-size: 9pt;
}

/* ═══════ 表格 ═══════ */
table {
    width: 100%;
    border-collapse: collapse;
    margin: 5mm 0;
    font-size: 9pt;
}
thead th {
    background: #1a1a2e;
    color: #f0e6d8;
    padding: 3mm 3.5mm;
    text-align: left;
    font-weight: 600;
    font-size: 9pt;
    letter-spacing: 0.3pt;
}
thead th:first-child {
    border-top-left-radius: 3pt;
}
thead th:last-child {
    border-top-right-radius: 3pt;
}
tbody td {
    padding: 2.5mm 3.5mm;
    border-bottom: 0.4pt solid #e8e0d4;
    color: #444;
}
tbody tr:nth-child(even) {
    background: #faf6f0;
}
tbody tr:last-child td:first-child {
    border-bottom-left-radius: 3pt;
}
tbody tr:last-child td:last-child {
    border-bottom-right-radius: 3pt;
}

/* ── 分隔线 ── */
hr {
    border: none;
    margin: 6mm 0;
    text-align: center;
    height: auto;
}
hr::after {
    content: "\\00B7  \\00B7  \\00B7  \\00B7  \\00B7  \\00B7  \\00B7  \\00B7  \\00B7  \\00B7";
    color: #ccc0b0;
    font-size: 8pt;
    letter-spacing: 4pt;
}

/* ── 列表 ── */
ul, ol {
    margin: 2mm 0;
    padding-left: 8mm;
}
li {
    margin-bottom: 1mm;
}
ul li::marker {
    color: #c87d3a;
}

/* ── 链接 ── */
a {
    color: #8b5e3c;
    text-decoration: none;
    border-bottom: 0.3pt solid #c87d3a;
}
"""


def md_to_html(md_text, title="行业速通报告", subtitle="行业黑话速通报告",
               meta_line="", author=""):
    """将 Markdown 转为带封面的 HTML"""

    # 用 markdown 库转换正文
    html_body = markdown.markdown(
        md_text,
        extensions=['tables', 'fenced_code', 'nl2br'],
        output_format='html5'
    )

    # 移除正文中的第一个 h1（会用在封面上）
    first_h1_match = re.search(r'<h1>(.*?)</h1>', html_body)
    if first_h1_match:
        extracted_title = first_h1_match.group(1)
        if not title or title == "行业速通报告":
            title = extracted_title
        html_body = html_body.replace(first_h1_match.group(0), '', 1)

    # 替换 CSS 中的页眉占位符
    css = CSS_TEMPLATE.replace("HEADER_TEXT", f"{title}")

    # 构建封面（杂志编辑风）
    cover_html = f"""
    <div class="cover">
        <div class="cover-badge">RENAIS · INDUSTRY GUIDE</div>
        <div class="cover-title-block">
            <div class="subtitle">行业黑话速通报告</div>
            <h1>{title}</h1>
        </div>
        <div class="cover-accent-bar"></div>
        <div class="cover-footer">
            {"<div class='meta'>" + meta_line + "</div>" if meta_line else ""}
            {"<div class='meta'>" + author + "</div>" if author else ""}
        </div>
    </div>
    """

    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <style>{css}</style>
</head>
<body>
{cover_html}
{html_body}
</body>
</html>"""

    return full_html


def main():
    parser = argparse.ArgumentParser(description="行业黑话速通报告 Markdown → PDF")
    parser.add_argument("input", help="输入的 Markdown 文件路径")
    parser.add_argument("output", help="输出的 PDF 文件路径")
    parser.add_argument("--title", default=None, help="报告标题")
    parser.add_argument("--author", default="", help="作者名（可选，不指定则封面不显示作者）")
    parser.add_argument("--no-html", action="store_true", help="不生成中间HTML文件")
    parser.add_argument("--html-only", action="store_true", help="只生成HTML，不生成PDF")
    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        md_text = f.read()

    # 提取元信息（跳过标题行和空行）
    meta_line = ""
    for line in md_text.split("\n"):
        stripped = line.strip()
        if not stripped:
            continue
        # 跳过标题行
        if stripped.startswith("#"):
            continue
        # 提取引用块中的元信息
        clean = stripped.lstrip(">").strip()
        if "研究日期" in clean or "切入角度" in clean:
            meta_line = clean
            break
        # 也匹配 "行业：XXX" 格式
        if clean.startswith("行业：") or clean.startswith("行业:"):
            meta_line = clean
            break

    html = md_to_html(md_text, title=args.title or "行业速通报告", meta_line=meta_line, author=args.author)

    # 保存 HTML
    html_path = args.output.replace('.pdf', '.html')
    if args.html_only:
        # --html-only 模式：HTML 即为最终输出，直接写到指定路径的 .html 版本
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(html)
        size_kb = os.path.getsize(html_path) / 1024
        print(f"[OK] HTML 已生成: {html_path} ({size_kb:.1f} KB)")
        return

    if not args.no_html:
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(html)
        print(f"[OK] HTML 已生成: {html_path}")

    # 转 PDF
    from weasyprint import HTML
    HTML(string=html).write_pdf(args.output)
    size_kb = os.path.getsize(args.output) / 1024
    print(f"[OK] PDF 已生成: {args.output} ({size_kb:.1f} KB)")


if __name__ == "__main__":
    main()
