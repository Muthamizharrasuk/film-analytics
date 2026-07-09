"""
Evaluation metrics, implemented from scratch (no sklearn.metrics imports).

Built alongside each model in its respective phase:
    - Phase 3 (revenue):   RMSE, MAE, R^2
    - Phase 4 (recsys):    RMSE on held-out ratings, precision@k, recall@k
    - Phase 5 (sentiment): accuracy, precision, recall, F1

TODO: implement as each phase needs them.
"""
