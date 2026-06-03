import json as json_104
from pathlib import Path as Path_104


cells_104 = []


def markdown_cell_104(source_104):
    return {"cell_type": "markdown", "metadata": {}, "source": source_104.splitlines(True)}


def code_cell_104(source_104):
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": source_104.splitlines(True),
    }


cells_104.append(markdown_cell_104("""# TrafficFlow IQ Learning Scaffold 104

This notebook is a TODO-based learning scaffold, not a ready-to-submit final solution.

Team members must complete, verify, interpret, and explain each step themselves.
"""))

cells_104.append(markdown_cell_104("""## 1. Setup and Naming Rule

Why this matters: reproducibility and project compliance both depend on consistent setup.

TODO:
- Confirm the notebook kernel is the `datamining` conda environment.
- Keep every user-defined name ending in `_104`, `_115`, or `_116`.
"""))

cells_104.append(code_cell_104("""import pandas as pd_104
import numpy as np_104
import matplotlib.pyplot as plt_104

from sklearn.model_selection import TimeSeriesSplit as TimeSeriesSplit_104
from sklearn.pipeline import Pipeline as Pipeline_104
from sklearn.preprocessing import StandardScaler as StandardScaler_104
from sklearn.linear_model import Ridge as Ridge_104
from sklearn.ensemble import RandomForestRegressor as RandomForestRegressor_115
from sklearn.ensemble import GradientBoostingRegressor as GradientBoostingRegressor_116
from sklearn.neural_network import MLPRegressor as MLPRegressor_116
from sklearn.metrics import mean_absolute_error as mean_absolute_error_104
from sklearn.metrics import root_mean_squared_error as root_mean_squared_error_104
from sklearn.metrics import r2_score as r2_score_104

random_seed_104 = 42
"""))

cells_104.append(markdown_cell_104("""## 2. Load and Inspect Dataset

Why this matters: assumptions about columns and time order must be verified before modeling.

TODO:
- Load `../traffic.csv`.
- Print shape, columns, missing values, and DateTime range.
- Confirm `ID` will not be used as a predictive feature.
"""))

cells_104.append(code_cell_104("""traffic_df_104 = pd_104.read_csv('../traffic.csv')

# TODO_104: inspect the first rows and dataset shape.
# TODO_115: verify expected columns exist.
# TODO_116: check missing values and duplicate rows.

traffic_df_104.head()
"""))

cells_104.append(markdown_cell_104("""## 3. DateTime Preparation

Why this matters: chronological ordering is central to avoiding leakage.

TODO:
- Convert `DateTime` to datetime.
- Sort by `Junction` and `DateTime`.
- Check whether each junction has hourly records or gaps.
"""))

cells_104.append(code_cell_104("""# TODO_104: complete and verify DateTime conversion.
traffic_df_104['DateTime_104'] = pd_104.to_datetime(traffic_df_104['DateTime'])
traffic_df_104 = traffic_df_104.sort_values(['Junction', 'DateTime_104']).reset_index(drop=True)

# TODO_115: write checks for timestamp gaps per junction.
# TODO_116: summarize number of rows per junction.
"""))

cells_104.append(markdown_cell_104("""## 4. Target Creation

Target:
`vehicles_next_hour_104 = Vehicles at time t+1 for the same junction`

Why this matters: shifting across the whole table would mix junctions and create wrong labels.
"""))

cells_104.append(code_cell_104("""# TODO_104: create the next-hour target using groupby shift.
traffic_df_104['vehicles_next_hour_104'] = traffic_df_104.groupby('Junction')['Vehicles'].shift(-1)

# TODO_115: verify the last row of each junction has missing target.
# TODO_116: drop rows with missing target only after feature engineering choices are clear.
"""))

cells_104.append(markdown_cell_104("""## 5. DateTime Features

Required features:
- hour, day_of_week, month, is_weekend, is_peak_hour
- cyclic hour/day features

TODO:
- Decide peak-hour definition and justify it in the report.
"""))

cells_104.append(code_cell_104("""# TODO_104: complete DateTime feature creation.
traffic_df_104['hour_104'] = traffic_df_104['DateTime_104'].dt.hour
traffic_df_104['day_of_week_104'] = traffic_df_104['DateTime_104'].dt.dayofweek
traffic_df_104['month_104'] = traffic_df_104['DateTime_104'].dt.month
traffic_df_104['is_weekend_104'] = traffic_df_104['day_of_week_104'].isin([5, 6]).astype(int)

# TODO_115: choose and justify local peak hours.
peak_hour_values_115 = [7, 8, 9, 17, 18, 19]
traffic_df_104['is_peak_hour_104'] = traffic_df_104['hour_104'].isin(peak_hour_values_115).astype(int)

traffic_df_104['hour_sin_104'] = np_104.sin(2 * np_104.pi * traffic_df_104['hour_104'] / 24)
traffic_df_104['hour_cos_104'] = np_104.cos(2 * np_104.pi * traffic_df_104['hour_104'] / 24)
traffic_df_104['day_sin_104'] = np_104.sin(2 * np_104.pi * traffic_df_104['day_of_week_104'] / 7)
traffic_df_104['day_cos_104'] = np_104.cos(2 * np_104.pi * traffic_df_104['day_of_week_104'] / 7)
"""))

cells_104.append(markdown_cell_104("""## 6. Lag and Rolling Features

Why this matters: traffic is autocorrelated, but rolling values must use only past observations.

Leakage warning:
- Do not compute rolling means using the current or future row.
- Use shifted values before rolling.
"""))

cells_104.append(code_cell_104("""# TODO_104: create lag features per junction.
traffic_df_104['lag_1_104'] = traffic_df_104.groupby('Junction')['Vehicles'].shift(1)
traffic_df_104['lag_2_104'] = traffic_df_104.groupby('Junction')['Vehicles'].shift(2)
traffic_df_104['lag_24_104'] = traffic_df_104.groupby('Junction')['Vehicles'].shift(24)

# TODO_115: create rolling features from shifted past values.
past_vehicle_series_115 = traffic_df_104.groupby('Junction')['Vehicles'].shift(1)
traffic_df_104['rolling_mean_3_104'] = past_vehicle_series_115.groupby(traffic_df_104['Junction']).rolling(3).mean().reset_index(level=0, drop=True)
traffic_df_104['rolling_mean_6_104'] = past_vehicle_series_115.groupby(traffic_df_104['Junction']).rolling(6).mean().reset_index(level=0, drop=True)
traffic_df_104['rolling_mean_24_104'] = past_vehicle_series_115.groupby(traffic_df_104['Junction']).rolling(24).mean().reset_index(level=0, drop=True)

# TODO_116: verify that no rolling feature uses the current row's Vehicles value.
"""))

cells_104.append(markdown_cell_104("""## 7. Modeling Table and Chronological Split

Why this matters: all models must use the same rows and same split for fair comparison.

TODO:
- Exclude `ID`.
- Drop rows with missing lag/rolling/target values.
- Split chronologically, not randomly.
"""))

cells_104.append(code_cell_104("""feature_columns_104 = [
    'Junction',
    'hour_104', 'day_of_week_104', 'month_104', 'is_weekend_104', 'is_peak_hour_104',
    'hour_sin_104', 'hour_cos_104', 'day_sin_104', 'day_cos_104',
    'lag_1_104', 'lag_2_104', 'lag_24_104',
    'rolling_mean_3_104', 'rolling_mean_6_104', 'rolling_mean_24_104',
]

target_column_104 = 'vehicles_next_hour_104'

modeling_df_104 = traffic_df_104.dropna(subset=feature_columns_104 + [target_column_104]).copy()
modeling_df_104 = modeling_df_104.sort_values('DateTime_104').reset_index(drop=True)

# TODO_104: create feature_matrix_104 and target_vector_104.
# TODO_115: create chronological train/validation/test boundaries.
# TODO_116: verify the test set dates are later than train dates.
"""))

cells_104.append(markdown_cell_104("""## 8. Model Placeholders

Required models:
- Ridge Regression or Linear Regression baseline
- Random Forest Regressor
- Gradient Boosting Regressor
- ANN / MLP Regressor

TODO:
- Complete model training yourself.
- Use scaling for Ridge and ANN.
- Keep random seeds fixed.
"""))

cells_104.append(code_cell_104("""# TODO_104: define train_feature_matrix_104, validation_feature_matrix_104, test_feature_matrix_104.
# TODO_115: define train_target_vector_104, validation_target_vector_104, test_target_vector_104.

ridge_pipeline_115 = Pipeline_104([
    ('standard_scaler_104', StandardScaler_104()),
    ('ridge_model_115', Ridge_104())
])

rf_model_115 = RandomForestRegressor_115(random_state=random_seed_104)
gbr_model_116 = GradientBoostingRegressor_116(random_state=random_seed_104)
ann_pipeline_116 = Pipeline_104([
    ('standard_scaler_104', StandardScaler_104()),
    ('ann_model_116', MLPRegressor_116(random_state=random_seed_104, max_iter=500))
])

# TODO_104: fit each model only on training data.
# TODO_115: tune using validation data only.
# TODO_116: evaluate final selected settings on test data once.
"""))

cells_104.append(markdown_cell_104("""## 9. Metrics and Comparison

Required metrics:
- MAE
- RMSE
- R2
- Optional MAPE

TODO:
- Build a comparison table.
- Interpret what each metric says about next-hour traffic prediction.
"""))

cells_104.append(code_cell_104("""def evaluate_predictions_104(actual_vector_104, predicted_vector_104):
    # TODO_104: verify formulas and explain them in viva.
    mae_value_104 = mean_absolute_error_104(actual_vector_104, predicted_vector_104)
    rmse_value_104 = root_mean_squared_error_104(actual_vector_104, predicted_vector_104)
    r2_value_104 = r2_score_104(actual_vector_104, predicted_vector_104)
    return {
        'mae_104': mae_value_104,
        'rmse_104': rmse_value_104,
        'r2_104': r2_value_104,
    }

# TODO_115: call evaluate_predictions_104 for each model.
# TODO_116: create metric_comparison_df_116.
"""))

cells_104.append(markdown_cell_104("""## 10. Congestion Alert Layer

Why this matters: prediction becomes more useful when converted into an alert decision.

TODO:
- Compute junction-wise thresholds from training data only.
- Apply thresholds to predicted next-hour traffic.
- Explain why using test data to choose thresholds would be leakage.
"""))

cells_104.append(code_cell_104("""# TODO_104: calculate congestion_threshold_by_junction_104 using training data only.
# TODO_115: create predicted_next_hour_104 from the selected model.
# TODO_116: create congestion_alert_116 labels such as low, medium, high.
"""))

cells_104.append(markdown_cell_104("""## 11. Explainability and Error Analysis

TODO:
- Compare feature importances or permutation importance.
- Inspect high-error examples.
- Explain whether errors are worse during peak hours or at specific junctions.
"""))

cells_104.append(code_cell_104("""# TODO_104: create feature importance or permutation importance analysis.
# TODO_115: inspect rows with largest absolute prediction errors.
# TODO_116: summarize findings in your own words.
"""))

cells_104.append(markdown_cell_104("""## 12. Final Review Before Report

Checklist:
- Chronological split used.
- `ID` excluded from features.
- No future values used in features.
- Scaling used for Ridge/ANN.
- Same split used for all models.
- Names follow `_104`, `_115`, `_116` rule.
- Team can explain every model and metric.
"""))

notebook_104 = {
    "cells": cells_104,
    "metadata": {
        "kernelspec": {
            "display_name": "Python datamining",
            "language": "python",
            "name": "datamining",
        },
        "language_info": {"name": "python", "pygments_lexer": "ipython3"},
    },
    "nbformat": 4,
    "nbformat_minor": 5,
}

Path_104("notebooks").mkdir(exist_ok=True)
Path_104("notebooks/TrafficFlow_IQ_learning_scaffold_104.ipynb").write_text(
    json_104.dumps(notebook_104, indent=2),
    encoding="utf-8",
)
