# TrafficFlow IQ Learning Scaffold

Academic ML course project scaffold for:

**TrafficFlow IQ: Explainable Next-Hour Traffic Prediction and Congestion Alert System**

Team:

- Shahriar Rizvi, Roll 2003104
- Tasfia, Roll 2003115
- Prety, Roll 2003116

## Academic Integrity Boundary

This repository is a learning scaffold only. It is not a ready-to-submit final report or final code solution.

The team must complete the TODO sections, verify assumptions, run experiments, interpret results, and write the final report in their own words.

## Required Environment

Always use the local conda environment:

```bash
conda activate datamining
```

If running a command without activating first:

```bash
conda run -n datamining python -m pytest
```

## Naming Rule

Every user-defined variable, function, class, notebook name, script name, output file name, and custom object name must end with one of:

- `_104`
- `_115`
- `_116`

Examples:

- `traffic_df_104`
- `feature_matrix_104`
- `target_vector_104`
- `ridge_model_115`
- `ann_model_116`

Avoid generic names such as `df`, `X`, `y`, `model`, `result`, `train_data`.

## Current Files

- `traffic.csv`: original dataset
- `project_plan_104.md`: project plan and methodology checklist
- `viva_checklist_115.md`: viva preparation and review questions
- `environment_notes_116.md`: conda and dependency guidance
- `notebooks/TrafficFlow_IQ_learning_scaffold_104.ipynb`: TODO-based notebook scaffold

## Git Workflow Requested

The project should be committed and pushed after each meaningful change.

Suggested local workflow:

```bash
git status --short
git add <changed_files>
git commit -m "describe change with suffix guidance"
git push
```

