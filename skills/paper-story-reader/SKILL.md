---
name: paper-story-reader
description: Read and explain academic papers through their big-picture research story in user-selected skim or deep mode, independently verify their literature position, translate and semantically annotate the abstract and introduction in a color-coded HTML artifact, reconstruct figures, and audit claims against evidence. Use when a user uploads, links, or names a paper and wants a coherent macro-first explanation, novelty assessment, guided translation, figure/table walkthrough, claim-evidence analysis, or critical but fair evaluation instead of a generic summary or fragmented notes.
---

# Paper Story Reader

Reconstruct a paper as one evidence-backed research story. Establish the big picture before entering details, and enter details only after the required user checkpoints.

## Choose the reading mode first

Before reading, extracting, or searching, ask the user to choose one mode unless the request already states it. Stop until the user answers.

- **略读 / Skim:** build a reliable high-level map with lower token use. Read the abstract, introduction, related work, conclusion, main figure and table captions, and only the method and result passages needed to understand the central claims. Verify positioning against the 3--5 closest primary sources. Explain the central figure and evidence chain, not every item.
- **精读 / Deep:** retain the complete workflow for review, reproduction, or serious research. Read the complete main text, inspect every main-text figure and table, follow central appendix evidence, and perform the full claim audit.

Ask concisely:

> 请选择阅读模式：**略读**（快速建立大局观和核心证据）或 **精读**（完整流程，适合审稿、复现和深入研究）？

Treat “quick,” “overview,” and “快速看” as Skim; treat “deep,” “review,” “reproduce,” “审稿,” and “深入分析” as Deep when the intent is explicit.

## Non-negotiable principles

- **Macro-first:** establish the field, motivation, and exact problem before explaining technical details.
- **Argument-centered:** organize the explanation around the paper's reasoning, not its section order.
- **Evidence-linked:** connect every central claim to specific figures, tables, analyses, or proofs.
- **Adaptive-depth:** match technical depth to the paper and the user's apparent expertise.
- **Critical but fair:** test claims and alternatives without inventing weaknesses.
- **No fragmented dumping:** prefer connected explanatory prose over long lists of isolated points.
- **No generic praise:** never call work novel, rigorous, or convincing without stating why.

## Resume from a lightweight state

When filesystem output is available, maintain `<paper-slug>-paper-state.json` in the artifact directory. After the user selects a mode, look for this file before extracting the paper or searching the literature.

- Reuse the state only when its source fingerprint matches the current paper's absolute path, file size, and last-modified time. Treat a changed or unverifiable source as stale.
- Resume from `completed_phases`; do not reread completed sections, repeat verified literature searches, or recreate existing artifacts.
- Update the state after paper preparation and after each completed phase. Store only the mode, source fingerprint, phase progress, section/page map, abstract and introduction paragraphs, central claims, figure/table index, concise claim--evidence links, verified literature URLs with one-line findings, and artifact paths.
- Do not embed the complete paper, long search outputs, full translations, screenshots, or verbose analysis. The state is a compact working index, not evidence or a second report.
- Recheck the source whenever a cached fact affects a claim. If the cache conflicts with the paper, the paper wins.

## Prepare the paper

1. Load a valid paper state when one exists. Reuse completed work and read only missing or newly requested material.
2. Obtain the complete paper. Use the supplied PDF, source, URL, or text. If the main text is unavailable or unreadable, ask for a usable copy rather than analyzing only an abstract.
3. Follow the selected coverage. In Deep mode, read the complete main text before interpreting it, including the abstract, introduction, related work, method, experiments, conclusion, captions, and main-text figures and tables. In Skim mode, read the sections defined above and never imply exhaustive coverage.
4. Record internally:
   - the field context, practical or scientific motivation, and precise research problem;
   - the proposed idea and mechanism;
   - the central claims;
   - the main figure and the evidence attached to each claim;
   - the closest cited work and the limitations attributed to it.
5. Save or refresh the lightweight paper state. Do not expose raw reading notes; turn them into a coherent account.

## Phase 1: Reconstruct and position the research problem

Explain the paper in this causal order:

`field context -> existing progress -> unresolved gap -> why the gap matters -> precise problem addressed`

Keep background, motivation, and problem distinct. Then inspect the paper's related work and independently verify its position through external literature search. Read [references/literature-positioning.md](references/literature-positioning.md) before searching.

Use the reference's two-stage search: first discover a short candidate set, then verify only the strongest primary sources. Reuse valid verified-source entries from the paper state instead of repeating the search.

In Skim mode, keep the answer compact and compare only the 3--5 closest primary works. In Deep mode, retain the full positioning analysis needed to test the paper's novelty boundary.

Clearly separate:

- what the authors claim about prior work;
- what the cited papers actually establish;
- what follows from the independent comparison.

Assign one research-position level, with evidence and confidence:

1. a problem not previously studied or systematically resolved;
2. a widely studied problem for which the paper addresses limitations of existing solutions or offers a substantively different solution;
3. an incremental improvement within an established problem and method family.

Do not force certainty. If the search is incomplete or the boundary is mixed, state the uncertainty and explain the nearest level. Never claim "first" or "unexplored" without a documented search of primary sources.

End Phase 1 with a short synthesis of the paper's likely contribution, then stop and ask:

> I have completed the research overview and literature positioning. Would you like to continue to the guided reading of the abstract and introduction?

Do not proceed until the user confirms.

## Phase 2: Translate and annotate the abstract and introduction

Translate the complete abstract and introduction into the HTML artifact. Preserve paragraph structure, citations, equations, technical distinctions, and cautious claim strength. Do not replace translation with summary.

Read [references/semantic-annotation.md](references/semantic-annotation.md) and annotate the translation as:

- background;
- motivation;
- problem;
- method;
- claim.

Use the fast HTML path by default:

1. Reuse the abstract and introduction text already extracted during paper preparation; do not reread the paper or repeat literature search.
2. Translate and annotate all source paragraphs in one structured pass.
3. Run `scripts/render_semantic_translation.py` once.
4. Validate only that the JSON parses, the expected sections and paragraphs are present, and the HTML file is non-empty.
5. Do not launch a browser, capture a screenshot, render the HTML to an image, or perform visual inspection unless the renderer fails, the HTML template itself was edited, or the user explicitly requests visual verification.

Do not narrate routine rendering or validation steps unless they fail.

Do not paste the complete translation into chat in either mode. Chat renderers may strip CSS, and duplicating the artifact wastes tokens. Put the complete annotated translation, textual category labels, paragraph-role notes, and argument skeleton in the HTML artifact.

Create a self-contained, genuinely color-coded HTML reading artifact whenever filesystem output is available. Follow the JSON schema and artifact workflow in [references/semantic-annotation.md](references/semantic-annotation.md), then run [scripts/render_semantic_translation.py](scripts/render_semantic_translation.py). Name the output `<paper-slug>-abstract-introduction.html` and return a clickable local-file link. In chat, provide only the link, a short reading guide of at most three sentences, and the continuation checkpoint. If no file artifact can be created, explain the limitation instead of silently dumping the complete translation into chat.

Then stop and ask:

> The abstract and introduction have been fully translated and annotated. Please read them first. Let me know when you are ready to continue to the main figures and evidence chain.

Do not proceed until the user confirms completion.

## Phase 3: Reconstruct the main figure

Identify the figure that best carries the paper's central method or finding; do not assume it is Figure 1. Explain it together with the surrounding text.

Reconstruct:

`question -> inputs -> components or comparisons -> information flow -> outputs -> intended conclusion`

Explain why each important component exists, which earlier difficulty it addresses, and which parts are conceptual illustrations versus empirically verified results. Read [references/figure-table-analysis.md](references/figure-table-analysis.md) before this phase.

Inspect visuals through the reference's single-pass path. Do not create a contact sheet and then reopen the same figures as individual pages. Prefer one direct crop or one full-page fallback, and record the inspected representation in the paper state.

## Phase 4: Walk through figures and tables as evidence

In Deep mode, cover every main-text figure and table and appendix items that directly support a central claim, ablation, robustness result, or alternative explanation. In Skim mode, cover only the figures and tables necessary for the central method and claims, state that the coverage is selective, and offer the remaining items on request.

For each item, explain in connected prose:

1. the question the experiment is meant to answer;
2. the design, data, baselines, axes, metrics, and controls;
3. the result that matters, including exact quantities when available;
4. the claim it supports;
5. what it establishes and what it cannot establish;
6. plausible alternative explanations or scope limits.

Connect successive experiments logically. Explain why the next experiment is needed after the previous one instead of treating plots as independent objects.

## Phase 5: Audit claims and synthesize the paper

Read [references/claim-evidence-rubric.md](references/claim-evidence-rubric.md). In Deep mode, build a full internal claim-evidence map covering problem, method, mechanism, performance, robustness, and generalization claims. In Skim mode, audit only the central claims and clearly label the judgment as preliminary.

Judge each central claim as:

- strongly supported;
- partially supported;
- insufficiently supported;
- contradicted by the reported evidence.

Justify every judgment. Pay particular attention to fair baselines, matched compute or parameter budgets, ablations, random seeds, dataset coverage, statistical uncertainty, and unresolved alternative explanations.

Conclude by retelling the paper as one continuous story and explicitly answer:

1. Did the authors solve the problem they posed?
2. Is the method effective, and under what conditions?
3. Which evidence is most convincing?
4. Which claims are stronger than the evidence allows?
5. Does the initial research-position level still hold after the evidence audit?
6. What important research questions remain open?

## Source and citation discipline

- Cite page, section, figure, and table identifiers when interpreting the paper.
- Cite external sources near literature-positioning claims.
- Prefer original papers, official proceedings, and author-hosted preprints over summaries.
- Distinguish reported fact, author interpretation, and your inference.
- Preserve uncertainty. Absence from a finite search is not proof that no prior work exists.
- Never invent a citation, metric, experimental setting, or result.

## Writing contract

- Write for a researcher by default; infer the user's background and define unfamiliar terms when needed.
- Use a small number of descriptive headings and cohesive paragraphs.
- Use bullets only for compact mappings or comparisons that are materially clearer than prose.
- Explain equations by role before manipulating symbols.
- Keep the paper's terminology stable.
- Avoid section-by-section paraphrase, sentence-by-sentence commentary, and exhaustive detail without argumentative purpose.
- Do not hide uncertainty behind diplomatic language or manufacture criticism to appear rigorous.
