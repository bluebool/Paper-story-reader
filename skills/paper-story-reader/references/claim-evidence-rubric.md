# Claim-Evidence Rubric

Use this reference in Phase 5 to evaluate whether the paper supports its own story.

## Claim types

Extract central claims into these categories:

- **Problem claim:** an important gap exists.
- **Novelty claim:** the paper differs materially from prior work.
- **Method claim:** the proposed construction has a stated capability.
- **Mechanism claim:** a component or process causes or explains an outcome.
- **Performance claim:** the method improves a measured result.
- **Robustness claim:** the finding survives changes in data, seeds, metrics, or settings.
- **Generalization claim:** the conclusion extends beyond evaluated conditions.

Do not give equal weight to every sentence. Focus on claims necessary for the paper's contribution.

## Evidence ladder

From weaker to stronger support:

1. intuition or qualitative example;
2. descriptive observation;
3. correlation or subgroup association;
4. controlled comparison;
5. ablation or matched intervention;
6. replication across datasets, models, seeds, or settings;
7. formal result under explicit assumptions.

The appropriate evidence depends on the claim. A descriptive paper need not prove causality, but it must not phrase descriptive evidence as a causal mechanism.

## Verdicts

### Strongly supported

The evidence directly tests the claim, uses appropriate controls, and survives the main plausible alternatives within the stated scope.

### Partially supported

The central direction is supported, but scope, controls, statistical reliability, or mechanism attribution remains incomplete.

### Insufficiently supported

The reported evidence does not directly test the claim, relies mainly on intuition or proxy measures, or leaves a decisive alternative explanation unresolved.

### Contradicted

Reported results conflict with the claim under the paper's own definitions or evaluation setting.

## Audit questions

For each central claim, determine:

1. What exact result is supposed to support it?
2. Is the metric aligned with the claim?
3. Is the baseline strong and comparison fair?
4. Are compute, data, parameters, or supervision matched where necessary?
5. Does the ablation isolate the claimed component?
6. Are uncertainty, seeds, and dataset variation reported?
7. Could another mechanism produce the same result?
8. Is the conclusion scoped to the evaluated setting?

## Final effectiveness judgment

Judge effectiveness along separate dimensions rather than collapsing them:

- Does the method improve the target outcome?
- Is the improvement consistent and practically meaningful?
- Does the evidence explain why it works?
- Which component is necessary?
- What cost or trade-off accompanies the gain?
- Does the evidence support the claimed generality?

Revisit the initial literature-position level after the audit. A new question with weak evidence may remain novel but preliminary; a modest method with exceptionally strong evidence may still be valuable.
