# SPEC: Job Finder

What we are building, what limits it, and how we know it is finished.
The order of work is in `PLAN.md`.

Last updated: 26 December 2026

## 1. Goal

A portfolio project for a junior ML / Python job.

The user enters a job title, a city and a salary. The app returns vacancies that match. If nothing matches, it shows the closest ones. If a vacancy has no salary, it shows an estimate.

It is **one project** that grows in three versions. Each version works on its own.

## 2. What the app must do

### Version 1: backend and filter

- Store vacancies in a database, so they survive a restart.
- Add a vacancy and reject bad data (for example, a negative salary).
- Show one vacancy, or a list.
- Filter by job title, city and minimum salary, in any combination.
- Title search looks for a word inside the title: "Python" finds "Senior Python Developer".
- Vacancies without a salary are not shown when the user filters by salary.

Known weakness: "Python" does not find "Backend Engineer". Version 2 improves this.

### Version 2: closest matches

- The user marks each condition as **must have** or **flexible**.
- Default: job title is "must have", and the city is relaxed first.
- "Same job title" means **the same type of work**, even if the title is different.
- If nothing matches, the app shows the closest vacancies and says which condition was relaxed.
- First simple rules, then cosine similarity on the descriptions.

### Version 3: salary prediction

- If a vacancy has no salary, the app shows an estimate **with a range**.
- An estimate is always marked as an estimate, never shown as a real salary.
- The app says which country's market the estimate describes.

## 3. What Kosty does, and what Claude does

- **Kosty** writes the code, runs it, and can explain every line.
- **Claude** explains new things from zero, sets tasks and reviews the code. Claude gives a full solution only when Kosty is really stuck.
- Stuck for more than 30 minutes: send the code and the error.

## 4. Limitations

| Limit | Decision |
|---|---|
| Time | 10 hours a week, separate from ML study |
| Deadline | Start applying for jobs in March 2027 |
| Money | $0, free tools only |
| Data | Public datasets only, no collecting from job sites |
| Market | A foreign dataset first; Ukrainian data (Djinni) can be added later |
| Freshness | The vacancies are old. This is a demo, not a place to find a job today |

### Not included

- User accounts and logins
- A fancy design (the FastAPI `/docs` page is enough)
- Live vacancies from job sites
- Docker and putting the app online: optional, only if there is time left

## 5. Data

One dataset must have **title, city, salary and description** together.

Candidate: LinkedIn Job Postings (Kaggle).

Continue with it only if:

- all four fields exist;
- at least 20% of rows have a salary (a rough limit);
- there are at least a few thousand salaries in total.

If it fails, change the dataset, not the project idea.

## 6. The project is finished when

- [ ] A stranger can start the app in 10 minutes using only the README.
- [ ] All three versions work, and all tests pass.
- [ ] A search with no exact match still returns useful vacancies.
- [ ] The salary model makes a smaller average error than simply guessing the median salary, on data it has never seen.
- [ ] The README shows the results honestly, including what works badly.
- [ ] The dataset, `.venv` and the database file are not on GitHub.

## 7. Kosty is ready for the interview when

Status: **proposed by Claude, waiting for Kosty's OK.**

- [ ] Explains the project in 5 minutes without notes.
- [ ] Opens any file and explains what each part does and why it is there.
- [ ] Writes a small new endpoint from an empty file in 30 minutes, without AI.
- [ ] Answers at least 8 of these 10 questions without notes:
  1. What happens between sending a request and getting an answer?
  2. Why a database and not a Python list?
  3. How does the filter work when some conditions are empty?
  4. What is cosine similarity, in simple words?
  5. Why is the filter not AI?
  6. Why do we split data into train and test?
  7. What is the average error of the model, and is it good?
  8. What did you compare the model with?
  9. Where does the model make the biggest mistakes, and why?
  10. What would you do differently with one more month?

This checks readiness to talk about **this project**. General ML questions are covered by the separate ML study plan.

## 8. Still unknown

- Does the LinkedIn dataset really have all four fields? (task T1)
- Are the salaries in the same units, for example per hour or per year? (task T1)
- Does the dataset license allow this use? (task T1)
