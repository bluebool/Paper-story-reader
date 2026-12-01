# Semantic Annotation for the Guided Translation

Use this reference in Phase 2 when translating the complete abstract and introduction.

## Categories and palette

| Category | Label | Color | Meaning |
|:--|:--|:--|:--|
| Background | `BACKGROUND` | Blue `#2563EB` | Established context, definitions, or field status |
| Motivation | `MOTIVATION` | Orange `#D97706` | Why the gap matters or why existing practice is inadequate |
| Problem | `PROBLEM` | Red `#DC2626` | The precise gap, question, obstacle, or target |
| Method | `METHOD` | Green `#059669` | The proposed idea, design, mechanism, or procedure |
| Claim | `CLAIM` | Purple `#7C3AED` | A contribution, result, interpretation, or asserted implication |

Do not classify a sentence by keywords alone. Use its argumentative role. One sentence may contain multiple spans with different roles.

## Delivery rule

Do not repeat the complete translation in chat. Chat renderers frequently strip inline CSS, and duplicating the HTML wastes tokens. The complete translation, semantic colors, and accessible textual labels belong in the generated HTML artifact.

The Phase 2 chat response should contain only:

1. a clickable link to the HTML file;
2. a reading guide of at most three sentences;
3. the checkpoint asking the user to confirm before continuing.

If an HTML artifact cannot be created, explain the limitation. Only then may the colored-square fallback be used, preferably after asking the user:

```markdown
🔵 **[BACKGROUND]** ...
🟠 **[MOTIVATION]** ...
🔴 **[PROBLEM]** ...
🟢 **[METHOD]** ...
🟣 **[CLAIM]** ...
```

Never rely on color alone.

## Automatic HTML artifact

In Phase 2, also create a self-contained HTML file with true color highlighting whenever filesystem output is available. Use `scripts/render_semantic_translation.py`; do not rewrite the full CSS template for every paper.

### Fast generation rule

- Reuse the abstract and introduction extracted in Phase 1; never extract or search for them again.
- Build the complete translation and semantic segments in one pass, then invoke the renderer once.
- Use structural validation only: parse the JSON, confirm all source paragraphs are represented, and confirm that the HTML exists and is non-empty.
- Do not open a browser, take a screenshot, convert the HTML to an image or PDF, or visually inspect it by default. Do so only when the renderer reports an error, the shared HTML template was modified, or the user explicitly requests visual verification.
- Do not send progress messages for routine rendering. Report only the finished artifact or a genuine failure.

1. Create a UTF-8 JSON file with this structure:

```json
{
  "document_title": "第二阶段：摘要与引言完整翻译",
  "paper_title": "论文标题译文",
  "paper_title_original": "Original paper title",
  "authors": "Author One, Author Two",
  "year": "2026",
  "source": "/absolute/path/to/source.pdf",
  "sections": [
    {
      "title": "摘要",
      "paragraphs": [
        {
          "segments": [
            {"category": "background", "text": "完整翻译文本。"},
            {"category": "problem", "text": "同一段中的问题陈述。"}
          ],
          "role": "该段在论证中的作用。"
        }
      ]
    }
  ],
  "argument_skeleton": ["核心论点一", "核心论点二"]
}
```

2. Use only these category values: `background`, `motivation`, `problem`, `method`, `claim`.
3. Preserve source paragraph boundaries: one source paragraph maps to one `paragraphs` entry; split only its semantic spans inside `segments`.
4. Run:

```bash
python scripts/render_semantic_translation.py INPUT.json OUTPUT.html
```

5. Name the output `<paper-slug>-abstract-introduction.html` in the current writable workspace. Return a clickable absolute link.
6. Keep the JSON as a working artifact only when useful; the deliverable is the standalone HTML.

## Translation rules

- Translate the complete abstract and introduction, including citations and parenthetical qualifications.
- Preserve paragraph boundaries and the order of reasoning.
- Preserve the strength of modal language: distinguish *may*, *suggests*, *shows*, and *proves*.
- Keep technical terms stable. On first use, provide the original term in parentheses when helpful.
- Preserve equations and symbols. Translate surrounding prose rather than rewriting the mathematics.
- Do not silently repair logical gaps in the source.
- Do not add criticism inside the translation. Put brief explanatory commentary after the paragraph.
- Add at most one sentence after a paragraph to explain its role when needed.

## Quality check

Before pausing for the user, verify that:

- no paragraph or sentence was omitted;
- background, motivation, and problem remain distinguishable;
- method descriptions were not mislabeled as claims;
- contribution claims remain claims rather than accepted facts;
- the output is readable as continuous prose despite the annotations.

Perform these checks from the structured translation and generated HTML source. Browser-based rendering is not part of the default quality check.
