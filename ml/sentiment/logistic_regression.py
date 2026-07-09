"""
Logistic regression for sentiment classification, trained via gradient
descent using the optimizer primitives in ml/common/optimizers.py.

sigmoid(z) = 1 / (1 + exp(-z))
loss = binary cross-entropy
gradient = X.T @ (predictions - y) / n

Built in Phase 5.

TODO(Phase 5): implement LogisticRegression class with .fit(), .predict_proba()
"""
