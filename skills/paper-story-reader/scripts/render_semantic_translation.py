#!/usr/bin/env python3
"""Render a semantic abstract/introduction translation as standalone HTML."""

from __future__ import annotations

import argparse
import html
import json
from pathlib import Path
from typing import Any


CATEGORIES = {
    "background": ("背景", "BACKGROUND"),
    "motivation": ("动机", "MOTIVATION"),
    "problem": ("问题", "PROBLEM"),
    "method": ("方法", "METHOD"),
    "claim": ("主张", "CLAIM"),
}


CSS = r"""
:root{--ink:#172033;--muted:#5d6678;--paper:#fff;--canvas:#f4f6fa;--line:#dfe4ec;
--background:#2563eb;--background-soft:#eff6ff;--motivation:#d97706;--motivation-soft:#fff7ed;
--problem:#dc2626;--problem-soft:#fef2f2;--method:#059669;--method-soft:#ecfdf5;
--claim:#7c3aed;--claim-soft:#f5f3ff}*{box-sizing:border-box}body{margin:0;color:var(--ink);
background:var(--canvas);font-family:"Noto Sans SC","Microsoft YaHei","PingFang SC",Arial,sans-serif;
line-height:1.82}main{width:min(980px,calc(100% - 40px));margin:38px auto 72px;padding:52px 62px 64px;
background:var(--paper);border:1px solid var(--line);border-radius:18px;box-shadow:0 14px 40px rgba(25,36,60,.08)}
h1,h2,h3{line-height:1.35}h1{margin:0 0 8px;font-size:2rem}h2{margin:48px 0 18px;padding-bottom:9px;
border-bottom:2px solid #edf0f5}.subtitle,.source{color:var(--muted)}.source{margin-top:6px;font-size:.94rem}
.legend{display:grid;grid-template-columns:repeat(5,minmax(120px,1fr));gap:10px;margin:30px 0 40px}
.legend-item{padding:9px 12px;border-radius:10px;border:1px solid currentColor;text-align:center;font-weight:700;font-size:.91rem}
.background{color:var(--background);background:var(--background-soft)}.motivation{color:var(--motivation);background:var(--motivation-soft)}
.problem{color:var(--problem);background:var(--problem-soft)}.method{color:var(--method);background:var(--method-soft)}
.claim{color:var(--claim);background:var(--claim-soft)}.paper-title{margin:20px 0 28px;padding:19px 22px;border-radius:12px;
background:#111827;color:#fff}.paper-title strong{display:block;font-size:1.25rem}.paper-title em{color:#cbd5e1}
.paragraph{margin:0 0 18px}.semantic{display:block;margin:9px 0;padding:12px 15px;border-left:5px solid currentColor;
border-radius:8px;color:var(--ink)}.semantic.background{border-left-color:var(--background)}.semantic.motivation{border-left-color:var(--motivation)}
.semantic.problem{border-left-color:var(--problem)}.semantic.method{border-left-color:var(--method)}.semantic.claim{border-left-color:var(--claim)}
.tag{display:inline-block;margin-right:8px;font-size:.84rem;font-weight:800}.background .tag{color:var(--background)}
.motivation .tag{color:var(--motivation)}.problem .tag{color:var(--problem)}.method .tag{color:var(--method)}.claim .tag{color:var(--claim)}
.role,.skeleton{margin:12px 0 24px;padding:11px 15px;color:#414b5f;background:#f7f8fb;border:1px solid #e7eaf0;
border-radius:8px;font-size:.95rem}.skeleton{margin-top:18px;padding:18px 20px;border-left:5px solid #334155}
@media(max-width:760px){main{width:calc(100% - 20px);margin-top:10px;padding:30px 22px 42px}.legend{grid-template-columns:1fr 1fr}h1{font-size:1.6rem}}
@media print{body{background:#fff}main{width:100%;margin:0;padding:20px;border:0;box-shadow:none}.semantic,.role,.skeleton{break-inside:avoid}}
"""


def esc(value: Any) -> str:
    return html.escape(str(value or ""), quote=True)


def require_object(value: Any, name: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ValueError(f"{name} must be an object")
    return value


def render(data: dict[str, Any]) -> str:
    sections = data.get("sections")
    if not isinstance(sections, list) or not sections:
        raise ValueError("sections must be a non-empty list")

    section_html: list[str] = []
    for section_index, section_raw in enumerate(sections):
        section = require_object(section_raw, f"sections[{section_index}]")
        paragraphs = section.get("paragraphs")
        if not isinstance(paragraphs, list):
            raise ValueError(f"sections[{section_index}].paragraphs must be a list")
        blocks = [f"<h2>{esc(section.get('title'))}</h2>"]
        for paragraph_index, paragraph_raw in enumerate(paragraphs):
            paragraph = require_object(
                paragraph_raw,
                f"sections[{section_index}].paragraphs[{paragraph_index}]",
            )
            segments = paragraph.get("segments")
            if not isinstance(segments, list) or not segments:
                raise ValueError("each paragraph must contain a non-empty segments list")
            rendered_segments: list[str] = []
            for segment_index, segment_raw in enumerate(segments):
                segment = require_object(segment_raw, f"segment[{segment_index}]")
                category = str(segment.get("category", "")).lower()
                if category not in CATEGORIES:
                    raise ValueError(f"unknown category: {category!r}")
                zh, en = CATEGORIES[category]
                rendered_segments.append(
                    f'<span class="semantic {category}"><span class="tag">'
                    f'[{esc(zh)}｜{esc(en)}]</span>{esc(segment.get("text"))}</span>'
                )
            role = paragraph.get("role")
            role_html = (
                f'<div class="role"><strong>段落作用：</strong>{esc(role)}</div>'
                if role
                else ""
            )
            blocks.append(f'<div class="paragraph">{"".join(rendered_segments)}{role_html}</div>')
        section_html.append("".join(blocks))

    skeleton = data.get("argument_skeleton")
    skeleton_html = ""
    if isinstance(skeleton, list) and skeleton:
        items = "".join(f"<li>{esc(item)}</li>" for item in skeleton)
        skeleton_html = f'<h2>论证骨架</h2><div class="skeleton"><ol>{items}</ol></div>'
    elif isinstance(skeleton, str) and skeleton.strip():
        skeleton_html = f'<h2>论证骨架</h2><div class="skeleton">{esc(skeleton)}</div>'

    title = data.get("document_title") or "摘要与引言完整翻译"
    source = data.get("source")
    source_html = f'<div class="source">来源：{esc(source)}</div>' if source else ""
    author_line = " · ".join(
        part for part in [str(data.get("authors") or ""), str(data.get("year") or "")] if part
    )
    legends = "".join(
        f'<div class="legend-item {key}">{esc(zh)} {esc(en)}</div>'
        for key, (zh, en) in CATEGORIES.items()
    )

    return f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><style>{CSS}</style></head><body><main>
<header><h1>{esc(title)}</h1><div class="subtitle">Paper Story Reader · 语义着色版</div>
<div class="source">{esc(author_line)}</div>{source_html}</header>
<section class="legend" aria-label="颜色图例">{legends}</section>
<div class="paper-title"><strong>{esc(data.get('paper_title'))}</strong><em>{esc(data.get('paper_title_original'))}</em></div>
{''.join(section_html)}{skeleton_html}</main></body></html>"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_json", type=Path)
    parser.add_argument("output_html", type=Path)
    args = parser.parse_args()

    data = json.loads(args.input_json.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("top-level JSON value must be an object")
    output = render(data)
    args.output_html.parent.mkdir(parents=True, exist_ok=True)
    args.output_html.write_text(output, encoding="utf-8")
    print(args.output_html.resolve())


if __name__ == "__main__":
    main()
