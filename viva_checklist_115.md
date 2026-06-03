# Viva Checklist 115

## Core Questions

- What is the exact prediction target?
- Why is `vehicles_next_hour_104` created using grouped shift by junction?
- Why should chronological split be used instead of random split?
- Why is `ID` excluded from predictive features?
- What is data leakage in this project?
- Why do Ridge Regression and ANN need feature scaling?
- Why do Random Forest and Gradient Boosting usually not require scaling?
- What do MAE, RMSE, and R2 mean?
- Why can RMSE be larger than MAE?
- What makes an alert threshold junction-specific?

## Methodology Checks

- Can every team member explain how lag features are created?
- Can every team member explain why rolling means must use shifted values?
- Can every team member describe the difference between train, validation, and test sets?
- Can every team member explain the final selected model in plain language?
- Can every team member explain one feature importance result?

## Naming Convention Audit

Check notebooks, scripts, output names, and custom objects:

- No `df`
- No `X`
- No `y`
- No `model`
- No `result`
- No `train_data`
- No custom name without `_104`, `_115`, or `_116`

Library class names such as `RandomForestRegressor` can stay unchanged.

Aliases must follow the rule:

```python
import pandas as pd_104
import numpy as np_104
```

## Reproducibility Audit

- Is the conda environment `datamining` used?
- Are random seeds fixed?
- Are package versions recorded?
- Are train, validation, and test boundaries documented?
- Are generated files named with suffixes?

## Report Writing Prompts

Use these as prompts, not final text:

- Describe the dataset and its time range.
- Explain how the next-hour target was created.
- Explain why the split is chronological.
- Summarize model comparison results.
- Explain the congestion alert threshold.
- Discuss limitations and possible improvements.

