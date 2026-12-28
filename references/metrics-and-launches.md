# Metrics, Experiments, and Launch Playbook

## Metric design

For every metric document:
- Name and decision it informs
- Formula, numerator, denominator, and unit
- Event or source of truth
- Eligible population and exclusions
- Time window, cohort, and segmentation
- Baseline, target, and owner
- Data quality limitations and privacy considerations

Use a balanced set:
- **North Star:** value delivered to users, linked to sustainable business outcomes
- **Input metrics:** behaviors believed to drive the outcome
- **Guardrails:** reliability, safety, support burden, accessibility, user trust, or cost
- **Diagnostic metrics:** funnel conversion, activation, adoption, retention, churn, and task success

Avoid vanity metrics without a decision use. Define metrics before reviewing results to reduce selective interpretation.

## Funnel analysis

Specify each step, eligible population, event semantics, time window, and drop-off calculation. Check instrumentation changes, duplicate events, missing data, seasonality, and segment mix before interpreting movement.

## Experiment plan

Include:
1. Hypothesis and rationale
2. Eligible population and assignment unit
3. Control and treatment
4. Primary outcome and guardrail metrics
5. Instrumentation and data-quality checks
6. Sample-size or duration rationale
7. Stopping and decision rules
8. Risks, consent, and user impact

Do not claim causal impact from observational comparisons. Do not claim statistical significance without a suitable design, assumptions, and analysis. If traffic is too low, consider qualitative tests or sequential learning and label limitations.

## Launch readiness

Review:
- User problem and value proposition
- Scope, known limitations, and acceptance criteria
- Accessibility and usability
- Security, privacy, and compliance review as needed
- Reliability, performance, monitoring, and rollback
- Support documentation and escalation path
- Analytics instrumentation and dashboards
- Pricing, packaging, communications, and localization
- Owners, dependencies, go/no-go criteria, and contingency plan

## Post-launch review

Compare outcomes with baseline and target. Segment results without overfitting. Include qualitative feedback, incidents, support themes, operational costs, and unintended effects. Record what changed, what remains uncertain, and the next decision.

## Product review template

- Objective:
- Launch or experiment:
- Baseline and period:
- Target:
- Observed result and period:
- Segment differences:
- Guardrails and unintended effects:
- Data quality caveats:
- Interpretation:
- Decision and owner:
- Follow-up actions:
