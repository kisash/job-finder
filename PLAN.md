# PLAN: Job Finder

The order of work. What we are building is in `SPEC.md`.

Kosty does the tasks, Claude explains and reviews.
A task is done only when its check passes. Hours are estimates.

## Start any time (independent tasks)

These need nothing else first. If you are stuck on one, switch to another.

| Task | Hours | What to do | How we check it |
|---|---|---|---|
| [x] **T1** Check the data | 3 | Open the dataset in pandas, find the four fields, count salaries, read the license | Passes the rules in SPEC, section 5. Start with 5,000 rows, then confirm on the whole file |
| [x] **T2** Git and GitHub | 2 | Create a repository and `.gitignore` | The code is on GitHub; the dataset and `.venv` are not |
| [ ] **T3** FastAPI basics | 2 | Write `/about` and `/double/{number}` from zero | `/double/5` returns 10. Kosty explains why `/double/abc` gives an error |
| [ ] **T4** SQL basics | 3 | Learn SELECT, WHERE, INSERT on a small table | Writes 5 queries without help |
| [ ] **T13** Text to numbers | 3 | Learn TF-IDF and cosine similarity on 5 short texts | Predicts which two texts are closest before running the code |

**Do T1 first.** It is independent, but most other tasks depend on it. T13 can wait until version 2.

## Version 1: backend and filter

| Task | Hours | Needs | How we check it |
|---|---|---|---|
| [ ] **T5** Clean the data: remove duplicates, put salaries in one unit | 4 | T1 | No duplicate ads; 20 random salaries checked by eye look realistic |
| [ ] **T6** Load the data into the database | 3 | T4, T5 | Number of rows in the database equals the clean file |
| [ ] **T7** Show one vacancy and a list | 2 | T3, T6 | An existing id returns the vacancy, a missing id returns 404 |
| [ ] **T8** Filter by title, city, salary | 4 | T7 | 5 searches give the same number of results as the same filter in pandas |
| [ ] **T9** Add a vacancy | 2 | T7 | A good vacancy is still there after a restart; a negative salary gives error 422 |
| [ ] **T10** Tests | 3 | T8, T9 | `pytest` passes; breaking the filter on purpose makes a test fail |
| [ ] **T11** README, release v1.0 | 2 | T2, T10 | A fresh copy from GitHub starts in 10 minutes using only the README |

## Version 2: closest matches

| Task | Hours | Needs | How we check it |
|---|---|---|---|
| [ ] **T12** "Must have" / "flexible" rules | 5 | T8 | A search with no exact match returns results, and "must have" is never broken |
| [ ] **T14** Similar vacancies by description | 5 | T5, T13 | For 10 vacancies, the top 5 similar ones are mostly the same type of work |
| [ ] **T15** Compare rules and similarity | 3 | T12, T14 | A table of 20 searches: which method was better, and why |
| [ ] **T16** Tests, README, release v2.0 | 2 | T11, T15 | `pytest` passes; the README shows the comparison |

## Version 3: salary prediction

| Task | Hours | Needs | How we check it |
|---|---|---|---|
| [ ] **T17** Train/test split and a simple guess (the median) | 3 | T5 | The average error of the simple guess is written down |
| [ ] **T18** Regression model | 6 | T17 | Smaller average error than T17 on test data |
| [ ] **T19** Study the mistakes | 3 | T18 | The 20 biggest errors are explained in the README |
| [ ] **T20** Add the estimate to the app | 4 | T8, T18 | A vacancy with no salary shows an estimate, a range and the market |
| [ ] **T21** Tests, README, release v3.0 | 3 | T16, T19, T20 | Every box in SPEC, section 6 is ticked |

## Interview

| Task | Hours | Needs | How we check it |
|---|---|---|---|
| [ ] **T23** Resume and GitHub page | 2 | T16 | The project is described in 3 lines with a real result |
| [ ] **T22** Practice interview with Claude | 4 | T21 | Every box in SPEC, section 7 is ticked |

## What can go in parallel later

After its needs are done, each of these pairs is independent:

- **T8 and T9**: filter and adding a vacancy
- **T12 and T14**: rules and similarity
- **T17-T18 and all of version 2**: the model needs only the clean data (T5)
- **T19 and T20**: studying mistakes and adding the estimate
- **T23 and version 3**: the resume can be ready after v2.0

## Dates

Start: Monday, 28 December 2026. Pace: 10 hours a week.

| Ready by | What | Hours |
|---|---|---|
| 17 January | Version 1 (with T1-T4) | 30 |
| 31 January | Version 2 (with T13) | 18 |
| 14 February | Version 3 | 19 |
| 21 February | Interview tasks | 6 |
| 28 February | Spare time for delays | |
| **1 March** | **Start applying** | **73 in total** |

## If something goes wrong

- **T1 fails:** find another dataset. T2, T3, T4 and T13 are still useful.
- **Version 1 is not ready by 24 January:** skip T9, not the ML part.
- **More than two weeks late:** simplify T14 and T15, and keep version 3, because ML is the main goal.
- **The model does not beat the simple guess:** check the data first, then write the result honestly. An explained failure is better than a hidden one.
