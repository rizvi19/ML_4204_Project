# Environment Notes 116

Always run this project in:

```bash
conda activate datamining
```

Verified locally:

```text
Python 3.13.0
pandas 2.3.1
scikit-learn 1.7.1
```

Useful checks:

```bash
conda run -n datamining python --version
conda run -n datamining python -c "import pandas as pd_104; print(pd_104.__version__)"
conda run -n datamining python -c "import sklearn as sklearn_104; print(sklearn_104.__version__)"
```

Recommended notebook launch:

```bash
conda run -n datamining jupyter notebook
```

If Jupyter is unavailable:

```bash
conda install -n datamining notebook ipykernel
conda run -n datamining python -m ipykernel install --user --name datamining --display-name "Python datamining"
```

