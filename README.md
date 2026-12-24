# Vendor Risk Copilot

Ask questions about vendor risk in plain English. Built on Databricks as a learning project, using synthetic data only.

## How it works

A language model (gpt-oss-20b) routes each question to one of three tools:

- **Policy:** the model picks the relevant policy file, then answers from it.
- **Data:** the model writes a SQL query over a table of 200 made-up vendors. Only queries starting with SELECT are run.
- **Predict:** a scikit-learn decision tree estimates a risk tier from data access level and open findings.

## Testing

| Question set | Result |
|---|---|
| 10 basic questions | 10/10 |
| 6 harder questions, after fixes | 6/6 |
| 6 new questions, first run | 6/6 |

The first run of the harder set showed three problems, which I fixed:

- Word-matching search missed rephrased questions, so the model now chooses the file.
- The SQL ignored the reassessment rule, so the rule is now in the prompt.
- The router confused data and prediction questions, so its instructions are clearer.

## Limitations

- The test sets are small and checked by hand.
- The data is synthetic. The classifier (92% on 50 held-out rows, 54% for always guessing the most common tier) is mostly relearning the rule used to generate it.
- Choosing a file by name works for 5 policies but would not scale to many documents.

## Files

Run `copilot.ipynb` in a Databricks Git folder. `makedata.py` creates the data, and `questions.csv` holds the basic test questions.