# Loan Eligibility and Credit Risk Prediction

A machine learning system that predicts whether a loan applicant is likely to default on repayment, with a web app where anyone can enter applicant details and get an instant risk assessment.

Built as my capstone project for the **Tech4Youth Advanced ICT Skills Training Programme** (ML/AI Engineering Track) at the Roar Hub, University of Nigeria, Nsukka.

**Live demo:** TODO (Streamlit link) | **API:** TODO (Vercel link)

---

## Why I built this

Lenders lose money when they approve loans that don't get repaid, and good applicants get turned away when lenders play it too safe. Both mistakes are costly. I wanted to see how well a model trained on past applications can separate the two, and, just as important, to understand what it gets wrong and why.

## The data

I used the **Home Credit Default Risk** dataset from Kaggle, specifically `application_train.csv`:

- About 307,000 loan applicants and 120+ features (income, loan amount, age, employment, family status and more)
- A `TARGET` column: `1` means the client had payment difficulties, `0` means they didn't
- Heavily imbalanced: only about 8% of applicants are defaulters
- Real-world messiness: missing values, categorical columns and a few oddities (for example, `DAYS_EMPLOYED` uses 365243 as a placeholder)

Source: https://www.kaggle.com/c/home-credit-default-risk

The data is not included in this repo. To reproduce my work, download `application_train.csv` from the link above and place it in `data/raw/`.

## My approach

1. **Exploratory data analysis:** looked at the class imbalance, missing values and the main drivers of default.
2. **Cleaning:** handled missing values, fixed the `DAYS_EMPLOYED` placeholder and encoded categorical features.
3. **Feature engineering:** created ratios such as credit-to-income, annuity-to-income and credit-to-goods-price, plus age in years.
4. **Splitting:** stratified train, validation and test sets, so the 8% default rate is preserved in each. All fitting (imputation, scaling, encoding) was done on training data only to avoid leakage.
5. **Modelling:** compared Logistic Regression, Decision Tree and Random Forest, using class weighting to deal with the imbalance.
6. **Evaluation:** accuracy, precision, recall, F1-score, ROC-AUC and confusion matrix, all reported on the held-out test set.
7. **Deployment:** a FastAPI backend serves the model and a Streamlit app provides the interface.

## Results

TODO: fill in after running the models on the test set.

| Model | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---|---|---|---|---|
| Logistic Regression | | | | | |
| Decision Tree | | | | | |
| Random Forest | | | | | |

**Why not just accuracy?** With only 8% defaulters, a model that predicts "no default" for everyone is about 92% accurate and completely useless. So I focus on recall, F1 and ROC-AUC for the defaulter class.

**Key findings:** TODO (best model, top features, what the false positives and false negatives cost a lender)

## Project structure

```
loan-credit-risk-prediction/
├── data/               # raw and processed data (not committed)
├── notebooks/          # EDA, preprocessing, modelling and evaluation
├── src/                # reusable code moved out of the notebooks
├── models/             # saved model
├── backend/            # FastAPI prediction API (Vercel)
├── frontend/           # Streamlit app
├── reports/figures/    # charts used in the report
├── requirements.txt
└── README.md
```

## Run it yourself

```bash
git clone https://github.com/<your-username>/loan-credit-risk-prediction.git
cd loan-credit-risk-prediction

python -m venv .venv
.venv\Scripts\activate          # Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Download the dataset into `data/raw/`, then run the notebooks in order:

1. `01_eda.ipynb`
2. `02_preprocessing_features.ipynb`
3. `03_modeling_evaluation.ipynb`

To run the app locally, TODO (add commands once the backend and frontend are built).

## The app

TODO: add screenshots and a short description of the inputs and outputs.

## Limitations and fairness

- The model learns from historical decisions, so it can inherit the biases in them. In a real lending system, sensitive attributes such as gender would need careful review, or removal, and the results should be checked across groups.
- It uses application data only. I did not use the extra credit-history tables from the competition.
- A prediction is a risk estimate, not a final decision. A real lender would combine it with human review.
- TODO: add anything I discover during the project.

## What I would do next

- Add credit-history features from the other Home Credit tables
- Try gradient boosting models such as XGBoost or LightGBM
- Tune the decision threshold based on the real cost of each type of error

## Acknowledgements

Thanks to my tutor and the Tech4Youth programme at the Roar Hub, UNN, and to Home Credit for releasing the dataset on Kaggle.

## About me

**[Your Name]**: ML/AI trainee, Tech4Youth Advanced ICT Skills Training Programme
GitHub: [your-username](https://github.com/your-username) | LinkedIn: TODO