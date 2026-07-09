"""
Matrix factorization recommender (SGD), built in Phase 4.

Decomposes the user-movie ratings matrix R (m users x n movies) into
P (user latent factors) and Q (movie latent factors) such that R ~ P @ Q.T

Core update rule per observed rating r_ij:
    error = r_ij - dot(P[i], Q[j])
    P[i] += lr * (error * Q[j] - reg * P[i])
    Q[j] += lr * (error * P[i] - reg * Q[j])

TODO(Phase 4): implement MatrixFactorization class with .fit() and .predict()
"""
