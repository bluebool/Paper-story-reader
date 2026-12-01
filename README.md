# Paper Story Reader

**Paper Story Reader** is an open-source Agent Skill for reading academic papers as coherent research arguments rather than as generic summaries or fragmented section notes.

It requires an AI agent to establish the paper's background, motivation, and exact problem before entering details, independently verify its position in the literature, and then explain its evidence at a depth chosen by the reader.

[中文说明](README.zh-CN.md)

## Why this project

Paper explanations produced by general-purpose AI systems often fail in one of two ways. They remain so broad that a researcher cannot see what the paper actually contributes, or they become so granular that the central research story disappears among many disconnected points.

Paper Story Reader offers two reading modes while keeping the paper's argument visible at every level:

- **Skim:** quickly reconstructs the research story, literature position, central figure, and decisive evidence.
- **Deep:** preserves the complete workflow for peer review, reproduction, and in-depth research.

```text
Choose Skim or Deep mode
        ↓
Read the mode-appropriate paper scope
        ↓
Reconstruct background → motivation → problem
        ↓
Verify related work and classify the research position
        ↓
PAUSE for the reader
        ↓
Generate a color-coded HTML translation of the complete abstract and introduction
        ↓
PAUSE for the reader
        ↓
Explain the central figures as evidence; audit every figure/table in Deep mode
        ↓
Audit claims, ablations, limitations, and unresolved questions
        ↓
Retell the paper as one evidence-backed story
```

## What the Skill does

- Asks the reader to choose Skim or Deep mode before analysis begins.
- In Skim mode, reads the argument-bearing sections and evidence needed to establish the paper's main story.
- In Deep mode, reads the complete main text before interpreting the contribution.
- Separates field background, research motivation, and the precise problem.
- Checks the paper's related-work framing against primary literature.
- Classifies the contribution as a new unresolved problem, a substantive solution to an established problem, or an incremental improvement.
- Translates and semantically annotates the complete abstract and introduction in a standalone color-coded HTML file, without duplicating the full translation in chat.
- Explains the main figure as a mechanism or argument, not as a list of visual elements.
- Connects every central claim to figures, tables, ablations, or proofs.
- Distinguishes what the evidence establishes from what it cannot establish.
- Produces a connected research narrative instead of a bullet dump.

## Installation

The installable Skill is located at [`skills/paper-story-reader`](skills/paper-story-reader).

For Codex on macOS or Linux:

```bash
mkdir -p ~/.agents/skills
cp -R skills/paper-story-reader ~/.agents/skills/paper-story-reader
```

For Codex on Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.agents\skills" | Out-Null
Copy-Item -Recurse -Force ".\skills\paper-story-reader" "$env:USERPROFILE\.agents\skills\paper-story-reader"
```

Start a new Codex task after installation so the Skill can be discovered.

For another agent that supports directory-based skills, copy the same folder into that product's Skill directory. The agent must be able to read the paper and browse primary literature for the full workflow.

## Usage

Invoke the Skill and supply a PDF, paper URL, or complete manuscript:

```text
Use $paper-story-reader to help me understand this paper.
```

The agent first asks you to choose a reading mode:

```text
Use $paper-story-reader in Skim mode to quickly understand this paper.
Use $paper-story-reader in Deep mode to review this paper rigorously.
```

If no mode is specified, the agent asks before reading the paper. It then returns the overview and verified literature position before pausing. In Phase 2, the complete annotated translation is written only to a color-coded HTML artifact; chat contains a link and a short reading guide. The agent pauses again before the figure and evidence analysis so that details do not overwhelm the research story.

See [`examples/prompts.md`](examples/prompts.md) for additional examples.

## Design principles

- **Macro-first:** establish the big picture before details.
- **Argument-centered:** follow the reasoning, not the table of contents.
- **Evidence-linked:** attach every major conclusion to evidence.
- **Adaptive-depth:** adjust detail to the paper and reader.
- **Critical but fair:** identify real weaknesses without manufacturing criticism.
- **No fragmented dumping:** do not confuse many bullets with depth.
- **No generic praise:** justify every evaluation.

## Repository structure

```text
.
├── skills/paper-story-reader/
│   ├── SKILL.md
│   ├── agents/openai.yaml
│   ├── references/
│   └── scripts/render_semantic_translation.py
├── examples/
├── tests/
├── README.md
├── README.zh-CN.md
└── LICENSE
```

The `SKILL.md` file contains the mandatory staged workflow. Detailed literature-positioning, semantic-annotation, figure-analysis, and claim-audit rules use progressive disclosure through `references/`.

## Validation

Run the repository checks with Python 3:

```bash
python tests/check_repository.py
```

The behavioral cases in [`tests/quality_cases.json`](tests/quality_cases.json) can be used for manual or automated forward evaluation with different models and papers.

## Scope

This Skill improves how an agent organizes and audits paper reading. It does not guarantee exhaustive literature coverage, replace domain expertise, or turn descriptive evidence into causal proof. Literature-position judgments must state their search scope and uncertainty.

## License

Released under the [MIT License](LICENSE).
