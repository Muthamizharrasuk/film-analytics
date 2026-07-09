"""
Shared optimization primitives, implemented from scratch with NumPy.

This is the single most important file in the repo — every model (revenue
regression, matrix factorization, sentiment logistic regression) will reuse
the gradient descent routine written here. Understand this file deeply and
the rest of the project is "just" a different loss function plugged in.

Built in Phase 2. Will contain:
    - batch gradient descent
    - mini-batch / stochastic gradient descent
    - (later) momentum, Adam

TODO(Phase 2): implement gradient_descent(X, y, loss_fn, grad_fn, lr, epochs)
"""
