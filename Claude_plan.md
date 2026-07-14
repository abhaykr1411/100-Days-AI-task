# 100 Days of Code — Back to Flow State (Data Science Track)

**Pace:** 1–2 hours/day
**Destination:** Data Science (Python, stats, ML models)
**Starting point:** Solid Python basics, working SQL (JOINs, GROUP BY, window functions, CTEs), no complex/GUI projects yet

A few things already stacked in your favor: your SQL fundamentals carry straight into the data wrangling phases below, and the RCA / AARRR / CIRCLE framework thinking you've been drilling for PM interviews maps almost exactly onto product & game analytics — several projects here will double as case-study practice. And since the goal is getting back into *flow*, not just ticking boxes, a handful of days are deliberately game-dev flavored — including one project that closes the loop by using AI to actually play a game.

---

## How This Works

- **Rhythm:** code first, read docs only when stuck. Every phase ends in something real you can show someone.
- **Miss a day?** Don't restart the streak — just pick up the next day. Restarting from zero is the #1 reason 100-day challenges die.
- **Commit daily to GitHub**, even a 3-line change. The visible history matters more than any single day's output.
- **Review days are not optional.** They're where the last week actually sinks in.
- Type the code yourself. Don't copy-paste from tutorials — break things on purpose, then fix them.

---

## The Roadmap

| Phase | Days | Theme | Milestone |
|---|---|---|---|
| 1 | 1–12 | Shake off the rust: Python + a real game | Playable Snake game |
| 2 | 13–24 | Pandas & data wrangling | Cleaned dataset + analysis |
| 3 | 25–34 | Visualization & storytelling | EDA notebook with insight memo |
| 4 | 35–48 | Statistics & probability | Monte Carlo game simulator |
| 5 | 49–54 | SQL + Python together | Game analytics "product report" |
| 6 | 55–70 | Machine learning foundations | Trained model + model card |
| 7 | 71–84 | Deep learning & applied AI | RL agent that learns to play a game |
| 8 | 85–96 | Capstone + deployment | Live, deployed data app |
| 9 | 97–100 | Portfolio & what's next | Polished GitHub + next-100 plan |

---

## Phase 1: Shake Off the Rust — Python + First Game (Days 1–12)

- [ ] **Day 1** — Set up Python 3.12 + VS Code, create a GitHub repo `100DaysOfCode-DS`, first commit with a README stating your goal.
- [ ] **Day 2** — Refresher scripts: FizzBuzz, a temperature converter, a CLI to-do list.
- [ ] **Day 3** — Rebuild the to-do list using functions and a dictionary of tasks; add list/dict comprehensions.
- [ ] **Day 4** — Install `pygame`, open a window, draw and move a rectangle with keypresses.
- [ ] **Day 5** — Build Snake: grid movement, wall collision.
- [ ] **Day 6** — Finish Snake: food, score, game-over screen. Push to GitHub with a screenshot/gif in the README.
- [ ] **Day 7** — Review day: reread Days 1–6, refactor one messy function, note 3 things that felt rusty.
- [ ] **Day 8** — NumPy basics: arrays, shapes, indexing, slicing vs. Python lists.
- [ ] **Day 9** — NumPy vectorized ops and broadcasting; rewrite one Snake calculation (e.g. collision distance) with it.
- [ ] **Day 10** — NumPy `random`: simulate 1,000 dice rolls, compute mean/std, prep a histogram.
- [ ] **Day 11** — 5–6 short NumPy practice problems (matrix ops, aggregations).
- [ ] **Day 12** — **Milestone:** simulate 10,000 games of a simple board/dice game with NumPy, print win probabilities.

## Phase 2: Pandas & Data Wrangling (Days 13–24)

- [ ] **Day 13** — Install pandas, load a CSV, explore `.head()`, `.info()`, `.describe()`.
- [ ] **Day 14** — Selecting & filtering: `.loc`/`.iloc`, boolean masks.
- [ ] **Day 15** — `groupby` — map it explicitly onto the SQL `GROUP BY` you already know; 3 exercises.
- [ ] **Day 16** — Merging/joining DataFrames — map onto SQL JOINs (inner/left/outer) you already know.
- [ ] **Day 17** — Missing data: `isna`, `fillna`, `dropna`, and when to drop vs. impute.
- [ ] **Day 18** — Duplicates and dtype conversion, basic string cleaning.
- [ ] **Day 19** — Review day: grab a video-game-sales dataset from Kaggle and just explore it, no deliverable.
- [ ] **Day 20** — **Start milestone:** clean that video game sales dataset — fix column names, dtypes, missing values.
- [ ] **Day 21** — Answer 5 questions with `groupby` + `sort_values` (e.g. top genre by region, sales trend by year).
- [ ] **Day 22** — Pivot tables and cross-tabs on the same dataset.
- [ ] **Day 23** — Write a short "findings" write-up in markdown — this is a habit that matters as much as the code.
- [ ] **Day 24** — **Milestone:** push the cleaned dataset + notebook + findings to GitHub.

## Phase 3: Visualization & Storytelling (Days 25–34)

- [ ] **Day 25** — Matplotlib: line, bar, scatter plots on your game sales data.
- [ ] **Day 26** — Matplotlib: subplots, titles, labels, and styling for actual readability.
- [ ] **Day 27** — Seaborn: `histplot`, `boxplot` — compare against yesterday's matplotlib versions.
- [ ] **Day 28** — Seaborn: correlation heatmaps.
- [ ] **Day 29** — Plotly: one interactive chart with hover tooltips.
- [ ] **Day 30** — New dataset: pick a food-delivery or app-usage dataset (nice overlap with your Zomato/Swiggy PM case work) and run a first-pass EDA.
- [ ] **Day 31** — Continue EDA: outlier detection, distribution checks.
- [ ] **Day 32** — Write a 1-page insight memo from the EDA — essentially CIRCLE-framework thinking applied to real data.
- [ ] **Day 33** — Review day: clean up two weeks of notebooks, every chart gets a title and axis labels.
- [ ] **Day 34** — **Milestone:** publish the EDA notebook (4–5 well-labeled charts + written takeaways).

## Phase 4: Statistics & Probability (Days 35–48)

- [ ] **Day 35** — Descriptive stats refresher: mean/median/mode/variance/std, by hand and with pandas.
- [ ] **Day 36** — Probability basics: independent vs. dependent events, conditional probability, small coded examples.
- [ ] **Day 37** — Distributions: normal, binomial, Poisson — plot each with `scipy.stats`.
- [ ] **Day 38** — Central Limit Theorem: simulate it by drawing samples from a skewed population.
- [ ] **Day 39** — Confidence intervals: compute a 95% CI for a sample mean, explain it in plain English.
- [ ] **Day 40** — Hypothesis testing: null vs. alternative, p-values, a t-test on two groups of fake data.
- [ ] **Day 41** — A/B testing: design a mock test for a product feature (ties directly to the metric-decline/RCA work from PM prep), run the t-test.
- [ ] **Day 42** — Correlation vs. causation: check correlations in your game sales data, note where a causal claim would be wrong.
- [ ] **Day 43** — Review day: redo one hypothesis test from scratch, no notes.
- [ ] **Day 44** — **Start milestone:** build a dice/card game simulator (e.g. simplified Blackjack) in plain Python.
- [ ] **Day 45** — Add game logic: turns, win conditions.
- [ ] **Day 46** — Run a Monte Carlo simulation: 50,000+ games, estimate win probabilities under different strategies.
- [ ] **Day 47** — Visualize the outcome distributions; compare to your gut estimate (good Fermi-estimation cross-check).
- [ ] **Day 48** — **Milestone:** push the simulator + a "what surprised me vs. my gut" write-up to GitHub.

## Phase 5: SQL + Python Together (Days 49–54)

- [ ] **Day 49** — Set up SQLite, load a dataset in via `pandas.to_sql`.
- [ ] **Day 50** — Query it with `pandas.read_sql` — rerun 3 of your earlier GROUP BY/JOIN queries against real SQL.
- [ ] **Day 51** — Design a small "game analytics" schema: players, sessions, purchases tables.
- [ ] **Day 52** — Populate it with fake data (Python or the `Faker` library).
- [ ] **Day 53** — Write analysis queries: DAU/WAU, cohort retention, revenue per user — this reuses your AARRR/RCA muscle, now on real SQL.
- [ ] **Day 54** — **Milestone:** write a short "product report" from the DB — a PM case study you built yourself. Push to GitHub.

## Phase 6: Machine Learning Foundations (Days 55–70)

- [ ] **Day 55** — scikit-learn basics: train/test split, fit linear regression on toy data.
- [ ] **Day 56** — Linear regression on real data: predict game sales from platform/genre/year.
- [ ] **Day 57** — Evaluate: MAE, RMSE, R² — what each actually tells you.
- [ ] **Day 58** — Feature engineering: one-hot encoding, scaling numeric features.
- [ ] **Day 59** — Logistic regression: binary classification (e.g. "hit game" yes/no from a sales threshold).
- [ ] **Day 60** — Classification metrics: accuracy, precision, recall, F1, confusion matrix — when each one matters.
- [ ] **Day 61** — Review day: re-derive precision/recall from a confusion matrix by hand.
- [ ] **Day 62** — Decision trees: fit, visualize, compare to logistic regression.
- [ ] **Day 63** — Random forests: compare to a single tree, inspect feature importances.
- [ ] **Day 64** — Cross-validation: k-fold CV and why one train/test split can mislead you.
- [ ] **Day 65** — Gradient boosting (XGBoost or LightGBM) on your classification dataset.
- [ ] **Day 66** — Hyperparameter tuning: `GridSearchCV`/`RandomizedSearchCV` on your best model.
- [ ] **Day 67** — **Start milestone:** pick a real Kaggle dataset (churn or review-score prediction) for an end-to-end project.
- [ ] **Day 68** — Full EDA + cleaning on it.
- [ ] **Day 69** — Train 2–3 model types, compare metrics.
- [ ] **Day 70** — **Milestone:** push your best model + a short "model card" (what it predicts, key metrics, limitations).

## Phase 7: Deep Learning & Applied AI (Days 71–84)

- [ ] **Day 71** — Build a single neuron + forward pass in raw NumPy — no framework, just to see what's actually happening.
- [ ] **Day 72** — Extend it with gradient descent on a toy problem.
- [ ] **Day 73** — Install Keras or PyTorch (pick one), build a tiny neural net on MNIST digits.
- [ ] **Day 74** — Train and evaluate it, plot training/validation loss curves.
- [ ] **Day 75** — Add a convolutional layer, compare accuracy to yesterday.
- [ ] **Day 76** — Review day: reread Day 71's code, comment every line in your own words.
- [ ] **Day 77** — NLP basics: tokenization, stopwords, TF-IDF.
- [ ] **Day 78** — Sentiment analysis on game/app reviews using TF-IDF + logistic regression.
- [ ] **Day 79** — Try a pretrained Hugging Face sentiment pipeline on the same reviews, compare results.
- [ ] **Day 80** — Reinforcement learning intro: the reward/state/action loop, set up `gymnasium`.
- [ ] **Day 81** — Implement Q-learning on a simple environment (FrozenLake or your own Tic-Tac-Toe).
- [ ] **Day 82** — Train the agent, plot reward-over-episodes to watch it actually learn.
- [ ] **Day 83** — Try CartPole, or turn your own Snake from Day 6 into an RL environment — full circle.
- [ ] **Day 84** — **Milestone:** clip of the trained agent playing + a plain-English write-up of what Q-learning is doing.

## Phase 8: Capstone + Deployment (Days 85–96)

- [ ] **Day 85** — Pick your capstone (game analytics dashboard, churn-prediction app, or a Kaggle competition) — write a 1-paragraph brief.
- [ ] **Day 86** — Data collection/cleaning.
- [ ] **Day 87** — EDA and feature engineering.
- [ ] **Day 88** — Train and compare 2–3 models, pick a winner.
- [ ] **Day 89** — Install Streamlit, get a bare-bones app loading your model.
- [ ] **Day 90** — Build the input form/UI — your first real GUI, closing that gap.
- [ ] **Day 91** — Wire up predictions and display results/charts in the app.
- [ ] **Day 92** — Polish: layout, captions, error handling for bad inputs.
- [ ] **Day 93** — Deploy for free (Streamlit Community Cloud or Hugging Face Spaces) — get a live link.
- [ ] **Day 94** — Review day: have 2 people try the live app, fix whatever breaks.
- [ ] **Day 95** — Write the project README: problem, approach, results, live link, screenshots.
- [ ] **Day 96** — **Milestone:** capstone fully live, linked from your GitHub profile.

## Phase 9: Portfolio & What's Next (Days 97–100)

- [ ] **Day 97** — Clean up GitHub, pin your best repos (Snake, sales analysis, Monte Carlo sim, RL agent, capstone).
- [ ] **Day 98** — Write a short post about the journey — freelance game dev to data science is a genuinely good story.
- [ ] **Day 99** — Pick your weakest area from the 100 days, spend one focused hour on it.
- [ ] **Day 100** — Reflect: write down what the next 100 days should cover (SQL at scale, MLOps, a specific ML specialization) and take stock of what you shipped.

---

## What You'll Have Shipped by Day 100

1. A playable Snake game
2. A NumPy-based game simulator
3. A cleaned & analyzed video game sales dataset
4. An EDA notebook with a written insight memo
5. A Monte Carlo game simulator
6. A SQL-based "game analytics" product report
7. A trained ML model with a model card
8. A reinforcement learning agent that plays a game
9. A deployed, interactive data app with a live link

That's nine concrete, showable pieces of work — the difference between "I studied data science" and "here's what I built."

---

## Tools & Free Resources

- **Python:** official docs, *Automate the Boring Stuff with Python* (free online)
- **Pandas/NumPy:** pandas.pydata.org, numpy.org, Kaggle's free "Pandas" micro-course
- **Visualization:** matplotlib.org, seaborn docs
- **Stats:** Khan Academy Statistics, *Think Stats* (free ebook)
- **ML:** scikit-learn docs, Kaggle's "Intro to ML" and "Intermediate ML" courses, StatQuest (YouTube) for intuition
- **Deep learning:** Keras/PyTorch tutorials, 3Blue1Brown's neural network series (YouTube), Hugging Face's free course
- **RL:** Gymnasium docs, Hugging Face Deep RL course (free)
- **Deployment:** Streamlit docs, Hugging Face Spaces
- **Datasets:** Kaggle, UCI ML Repository

---

## A Note on Pacing

1–2 hours a day for 100 days is roughly 100–200 total hours — enough to go from rusty-but-Python-literate to someone who can wrangle data, run real statistical tests, train and evaluate models, and ship a deployed app. It won't make you a research scientist, but it's genuinely enough to be dangerous in interviews and comfortable on the job. If a day's task runs long, it's fine to split it across two sessions — the review days exist precisely to absorb that kind of drift.
