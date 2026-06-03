# Project Plan 104

## Goal

Predict next-hour traffic flow for the same junction:

```text
vehicles_next_hour_104 = Vehicles at time t+1 within each Junction
```

Then create a congestion alert layer using junction-wise thresholds.

## Step 1: Data Understanding

Why this matters: time-series ML can fail silently if timestamps, junction grouping, or ordering are wrong.

TODO:

- Verify columns: `DateTime`, `Junction`, `Vehicles`, `ID`.
- Confirm `DateTime` is hourly or identify missing hours.
- Check vehicle count distribution per junction.
- Confirm `ID` is not used as a meaningful predictive feature.

## Step 2: Target Creation

Why this matters: the target must come from the next hour for the same junction only.

TODO:

- Sort by `Junction` and `DateTime`.
- Create `vehicles_next_hour_104` using grouped shift by `Junction`.
- Drop rows where the target is missing after shifting.
- Explain why this is not leakage: the shifted value is the label, not a training feature.

## Step 3: Feature Engineering

Why this matters: traffic patterns depend on time, day, seasonality, and recent history.

Required DateTime features:

- `hour_104`
- `day_of_week_104`
- `month_104`
- `is_weekend_104`
- `is_peak_hour_104`
- `hour_sin_104`, `hour_cos_104`
- `day_sin_104`, `day_cos_104`

Required lag and rolling features per junction:

- `lag_1_104`
- `lag_2_104`
- `lag_24_104`
- `rolling_mean_3_104`
- `rolling_mean_6_104`
- `rolling_mean_24_104`

Leakage check:

- Rolling means must use only past values. A safe pattern is `groupby(...).shift(1).rolling(...)`.

## Step 4: Chronological Split

Why this matters: random split lets future patterns influence training and makes results overoptimistic.

TODO:

- Sort final modeling table by `DateTime`.
- Use a time-based split such as first 70 percent train, next 15 percent validation, final 15 percent test.
- Keep the same split for every model.

## Step 5: Models

Required models:

- Ridge Regression or Linear Regression baseline
- Random Forest Regressor
- Gradient Boosting Regressor
- ANN / MLP Regressor

Fair comparison rules:

- Use identical features and split for all models.
- Scale features for Ridge or Linear Regression and ANN.
- Tree models do not require scaling, but using a pipeline is acceptable if explained.
- Keep random seeds fixed where supported.

## Step 6: Metrics

Required metrics:

- MAE
- RMSE
- R2
- Optional MAPE

TODO:

- Build one comparison table.
- Interpret each metric in traffic context.
- Identify which model is best and why, not only by score.

## Step 7: Congestion Alerts

Why this matters: the system should turn predictions into operational alerts.

Suggested approach:

- Calculate junction-wise thresholds from training data only.
- Example: high congestion threshold is the 75th or 80th percentile of `Vehicles` per junction.
- Compare `predicted_next_hour_104` against the threshold for each junction.

TODO:

- Justify threshold choice.
- Report alert precision-style observations if manually inspectable.
- Include examples for low, medium, high predicted congestion.

## Step 8: Explainability

Suggested explanation methods:

- Linear model coefficients after scaling.
- Random Forest or Gradient Boosting feature importances.
- Permutation importance on validation or test data.
- Optional SHAP only if the team understands and can explain it.

TODO:

- Explain which features were most influential.
- Check whether lag and rolling features dominate.
- Connect findings to real traffic behavior.

