# Film Analytics Engine

A film analytics platform built from first principles — no `model.fit()` shortcuts on
the core algorithms. Three ML systems, each implemented by hand before being validated
against a library:

1. **Recommendation engine** — matrix factorization (SGD) over a user-movie ratings matrix
2. **Sentiment analysis** — bag-of-words + logistic regression trained from scratch on movie reviews
3. **Revenue prediction** — regularized regression (and later, boosted trees) over budget/cast/genre features

## Why build it this way

Every model in `ml/` is implemented with raw NumPy — gradient descent, loss functions,
and weight updates written by hand. Library versions (scikit-learn, `surprise`) are used
only afterward, as a correctness check, never as the implementation.

## Roadmap

- [x] Phase 0 — Repo scaffolding
- [ ] Phase 1 — Data pipeline (TMDB ingestion, MovieLens loader, Supabase schema) + EDA
- [ ] Phase 2 — Shared optimizer module (`ml/common/optimizers.py`) — gradient descent from scratch
- [ ] Phase 3 — Revenue regression (ridge regression via GD)
- [ ] Phase 4 — Matrix factorization recommender
- [ ] Phase 5 — Sentiment analysis (BoW + logistic regression)
- [ ] Phase 6 — FastAPI layer wrapping trained models
- [ ] Phase 7 — React frontend
- [ ] Phase 8 — Deploy (Railway/Vercel/Supabase)
- [ ] Phase 9+ — Growth: gradient-boosted trees, embeddings, poster/trailer CV models

## Repo structure

```
film-analytics/
├── data/
│   ├── ingestion/     # TMDB pull scripts, MovieLens loader
│   ├── raw/            # untouched pulled data (gitignored)
│   └── processed/      # cleaned/feature-engineered data (gitignored)
├── ml/
│   ├── common/          # optimizers.py, metrics.py — shared across all 3 models
│   ├── recsys/           # matrix factorization
│   ├── sentiment/         # BoW vectorizer + logistic regression
│   └── revenue/            # regression models
├── api/                # FastAPI — serves trained models
├── frontend/            # React
├── notebooks/            # EDA + experiment scratchpad
└── tests/
```

## Local setup

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # then fill in your own keys
```

## Environment variables

See `.env.example`. You'll need a free [TMDB API key](https://www.themoviedb.org/settings/api)
and a Supabase project URL + key.

## Running the API (once Phase 6 is reached)

```bash
uvicorn api.main:app --reload
```
