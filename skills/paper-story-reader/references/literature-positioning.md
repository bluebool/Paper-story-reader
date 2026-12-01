# Literature Positioning

Use this reference during Phase 1 to independently assess where a paper sits in its field.

## Search sequence

1. Extract the paper's explicit novelty statements and its closest cited works.
2. Open the primary sources behind those citations. Verify what they actually solve, not merely how the target paper describes them.
3. Search by the exact problem, method family, claimed limitation, and task setting.
4. Search for surveys or benchmarks to understand whether the problem is established, emerging, or peripheral.
5. Identify the two to five closest works. Compare problem definition, assumptions, method, evidence, and scope.
6. Search for work that could falsify the target paper's novelty framing, including earlier versions, concurrent work, and methods under different names.

Prefer original papers, proceedings, official repositories, and reliable bibliographic indices. Cite sources directly. If browsing is unavailable, mark the positioning as provisional and do not assign high confidence.

## Separate three layers of interpretation

Always distinguish:

- **Author positioning:** what the paper says is missing.
- **Verified literature:** what the closest papers demonstrably contain.
- **Independent judgment:** the resulting comparison and its limits.

Do not treat citation absence as proof of novelty. Do not treat conceptual similarity as identity without comparing the research question and evidence.

## Three-level classification

### Level 1: Previously unstudied or unsystematically resolved problem

Use only when the closest work does not directly formulate or systematically answer the same question. Evidence should show a genuine difference in the research object, target quantity, or required explanation, not merely different terminology.

Prefer wording such as:

> Within the verified literature scope, I did not find prior work that directly studies X under Y and evaluates it through Z.

State search scope and confidence. Avoid absolute claims that no work exists.

### Level 2: Established problem with a substantive new solution

Use when the problem is already active but existing methods have a documented limitation that the paper directly addresses. Verify that the proposed contribution changes the method, assumptions, analysis, or evidence rather than only adding another benchmark.

State the closest baseline and the exact limitation addressed.

### Level 3: Incremental improvement in a mature line

Use when the problem, evaluation protocol, and broad method family are established, and the main contribution is a performance gain, scaling result, component modification, or domain extension.

Incremental does not mean valueless. Explain whether the gain is practically important, unusually robust, or obtained under a meaningful constraint.

## Mixed cases

A paper may introduce a Level 1 question but offer only a preliminary answer, or solve a Level 2 problem while reporting Level 3 empirical gains. Select the level that best describes the paper's central contribution and explicitly state the mixed aspects.

Report confidence as high, medium, or low based on:

- coverage of close prior work;
- clarity of problem equivalence;
- availability of primary sources;
- possibility of work under different terminology.

## Positioning output

Write a short narrative that answers:

1. What research line does the paper enter?
2. What are the closest works?
3. What do those works already establish?
4. What remains different in the target paper?
5. Which level best fits, and with what confidence?

Do not turn this into a bibliography dump. Every cited work must help establish the boundary of the contribution.
