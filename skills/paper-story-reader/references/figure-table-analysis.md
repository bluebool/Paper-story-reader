# Figure and Table Analysis

Use this reference in Phases 3 and 4.

## Identify the main figure

The main figure is the item that best carries the paper's central mechanism or finding. It may be an overview diagram, a central result, or a multi-panel synthesis. Identify it from its argumentative role rather than its number.

Read the caption, surrounding paragraphs, method definitions, and referenced appendix material before explaining it.

## Explain a method or overview figure

Reconstruct the figure in this order:

1. the question or failure mode that motivates it;
2. inputs and assumptions;
3. components and their roles;
4. data or information flow;
5. training and inference differences, if any;
6. outputs and optimization targets;
7. which parts are proposals, illustrations, or measured findings.

Do not merely inventory boxes and arrows. Explain why the system needs each transition.

## Explain an experimental figure or table

Establish:

- the hypothesis being tested;
- the unit of analysis and dataset scope;
- axes, legends, metrics, uncertainty, and aggregation;
- baselines and whether the comparison is fair;
- the exact pattern or quantity that matters;
- which claim the result supports;
- what alternative explanation remains.

For multi-panel figures, first explain the common question, then the role of each panel, and finally what is learned only by comparing the panels.

## Connect the evidence

Use transitions that explain experimental necessity. Typical relationships include:

- performance result -> ablation to locate the source of gain;
- correlation -> intervention to test functional dependence;
- average result -> subgroup analysis to expose heterogeneity;
- main benchmark -> robustness check to test scope;
- positive result -> failure case to delimit the claim.

Avoid treating every plot as a separate story.

## Coverage rule

Explain every main-text figure and table. Also include appendix evidence when it directly supports:

- a central claim;
- an ablation or mechanism attribution;
- robustness or statistical reliability;
- a response to an obvious alternative explanation.

Summarize routine implementation tables unless the user asks for exhaustive appendix coverage.

## Interpretation boundaries

Explicitly distinguish:

- correlation from intervention;
- predictive performance from calibration;
- average improvement from per-instance behavior;
- statistical significance from practical importance;
- in-domain evidence from generalization;
- absence of degradation from equivalence.

Do not infer causality, universality, or mechanism beyond the experimental design.
