# Credit Insight - Loan Default Risk Explorer

Credit Insight is a machine learning project I built to explore how applicant information can be used to estimate the likelihood of loan repayment difficulties.

It combines an XGBoost classification model, a FastAPI backend and a Streamlit dashboard. Users can explore sample applicant profiles, review their financial information, generate predictions and compare the model's estimated risk across profiles.

I developed this project as my capstone for the **Tech4Youth Advanced ICT Skills Training Programme (AI/ML Track)** at Roar Hub, University of Nigeria, Nsukka.

## The problem

Loan default prediction involves more than identifying applicants who might experience repayment difficulties. It also involves understanding the errors a model can make.

Missing applicants who experience payment difficulties can create losses for lenders. Incorrectly flagging applicants who would have repaid can also lead to unfair outcomes.

I built this project to explore that classification problem, work with an imbalanced dataset, evaluate different modelling approaches and turn a trained model into an application people can interact with.

## What Credit Insight does

The dashboard provides a simple way to explore the model and its predictions.

- **Applicant profiles:** Select from three sample applicant profiles with different predicted risk levels.
- **Applicant overview:** Review details such as age, employment, education, family status and occupation.
- **Financial snapshot:** Examine income, credit amount, annuity and goods price.
- **Risk prediction:** Generate an estimated probability of payment difficulty for the selected applicant.
- **Model performance:** Review evaluation metrics from the held-out test dataset.
- **Profile comparison:** Compare the predicted probabilities of the demonstration applicants.

The current version uses predefined sample profiles rather than accepting arbitrary applicant information. This keeps the application focused on exploring the trained model and its predictions.

## Dataset

The project uses the **Home Credit Default Risk** dataset from Kaggle, specifically `application_train.csv`.

[View the Home Credit Default Risk dataset on Kaggle](https://www.kaggle.com/competitions/home-credit-default-risk)

The training dataset contains:

- 307,511 applicant records.
- 122 columns, including the applicant identifier and target.
- 120 input features used by the final model.
- A binary target named `TARGET`.

The target is defined as follows:

| Target | Meaning |
|---|---|
| `0` | No payment difficulties recorded |
| `1` | Payment difficulties recorded |

One of the main challenges is class imbalance. Approximately 8.07% of the records belong to the positive class, while 91.93% belong to the negative class.

This matters because a model can achieve high accuracy simply by predicting the majority class most of the time. Accuracy alone would therefore give an incomplete picture of its performance.

The raw dataset is not included in this repository. To reproduce the notebook work, download `application_train.csv` from Kaggle and place it in:

```text
data/raw/application_train.csv
```

## Data preparation

The project involved exploring the dataset, preparing the input features, training classification models and evaluating their performance.

The preparation process covered:

- Inspecting the dataset structure and target distribution.
- Examining missing values across numerical and categorical features.
- Separating the target and applicant identifier from the model inputs.
- Imputing missing numerical values using the median.
- Imputing missing categorical values using the most frequent value.
- Encoding categorical variables with one-hot encoding.
- Combining preprocessing and classification into a single scikit-learn pipeline.

Keeping preprocessing inside the pipeline ensures that the same transformations are applied when the saved model receives applicant records. It also helps prevent information from the validation or test data from leaking into preprocessing during training.

The final model uses 120 input features. The applicant identifier (`SK_ID_CURR`) and target (`TARGET`) are excluded from the model inputs.

## Model development

I explored several classification approaches during development, including Logistic Regression, Decision Tree and Random Forest models.

For the application, I selected an **XGBoost classifier** and saved it together with its preprocessing pipeline.

The final pipeline uses:

- Median imputation for numerical features.
- Most-frequent-value imputation for categorical features.
- One-hot encoding for categorical variables.
- XGBoost for binary classification.

The dataset was divided into training, validation and test sets using stratified sampling:

| Dataset split | Share | Records |
|---|---:|---:|
| Training | 70% | 215,257 |
| Validation | 15% | 46,127 |
| Test | 15% | 46,127 |

Stratification preserves the approximate class distribution across the three splits.

The validation set was used to select the classification threshold. A threshold of **0.15** gave the highest F1-score among the thresholds evaluated.

The application uses this threshold to convert a predicted probability into a binary classification. It is a modelling choice, not a universal lending standard.

## Model evaluation

The final model was evaluated on the held-out test set.

| Metric | Test result |
|---|---:|
| Precision | 24.88% |
| Recall | 41.97% |
| F1-score | 31.24% |
| ROC-AUC | 0.7601 |
| PR-AUC | 0.2471 |

### Understanding the results

- **Precision:** Of the applicants flagged by the model, approximately 24.88% belonged to the positive class.
- **Recall:** The model identified approximately 41.97% of the applicants who belonged to the positive class.
- **F1-score:** The balance between precision and recall was 31.24%.
- **ROC-AUC:** The model achieved 0.7601, indicating its ability to distinguish between the two classes across different thresholds.
- **PR-AUC:** The precision-recall area was 0.2471, providing another view of performance that is particularly useful with an imbalanced target.

These results show that the model identifies some applicants with payment difficulties, but its predictions are far from perfect. Its precision and recall leave room for improvement.

I chose to report these metrics rather than rely on accuracy alone because missing positive cases and incorrectly flagging negative cases are both important errors in this problem.

## Application architecture

The project has two main application components.

### FastAPI backend

The backend loads the saved model, model metadata and sample applicant profiles.

It exposes endpoints for retrieving applicant information, inspecting model details, comparing profiles and generating predictions.

### Streamlit frontend

The frontend communicates with the backend and presents the information in an interactive dashboard.

Users can select an applicant, inspect their details, request a prediction and compare the demonstration profiles.

The saved model and preprocessing pipeline are loaded by the backend rather than retrained whenever a prediction is requested.

### API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API welcome message and status |
| GET | `/health` | Check whether the API is running |
| GET | `/profiles` | Retrieve sample applicant profiles |
| GET | `/model-info` | Retrieve model information and test metrics |
| GET | `/profile-comparison` | Compare predicted probabilities |
| POST | `/predict` | Generate a prediction for a selected profile |

The prediction endpoint accepts a profile identifier:

```json
{
  "profile_id": 1
}
```

The deployed backend is available at:

https://credit-insight-loan-default-risk.vercel.app/

Interactive API documentation:

https://credit-insight-loan-default-risk.vercel.app/docs

For local development, the API documentation is available at `http://127.0.0.1:8000/docs`.

## Deployment

### FastAPI backend

The backend is deployed on Vercel:

- **API:** https://credit-insight-loan-default-risk.vercel.app/
- **API documentation:** https://credit-insight-loan-default-risk.vercel.app/docs

### Streamlit frontend

The frontend is deployed on Streamlit Community Cloud.

- **Live application:** [Open Credit Insight](https://credit-insight-loan-default-risk.streamlit.app/)

Deployment configuration:

- **Repository:** `Ogbodo-Oluebube/credit-insight-loan-default-risk`
- **Branch:** `main`
- **Main file path:** `frontend/app.py`
- **Dependencies:** `frontend/requirements.txt`

In the Streamlit app's Advanced settings, configure the following secret:

```toml
API_URL = "https://credit-insight-loan-default-risk.vercel.app"
```

The frontend reads this value through Streamlit Secrets. The local `.env` file is not required on the hosted application.

## Running the project locally

### Requirements

- Python 3.14.3 (the version used during development).
- pip.
- Git.

### 1. Clone the repository

Clone the repository:

```powershell
git clone https://github.com/Ogbodo-Oluebube/credit-insight-loan-default-risk.git

cd credit-insight-loan-default-risk
```

### 2. Create and activate a virtual environment

Run these commands from the project root:

```powershell
python -m venv .venv

.\.venv\Scripts\Activate.ps1
```

### 3. Install the backend dependencies

```powershell
pip install -r backend/requirements.txt
```

### 4. Install the frontend dependencies

```powershell
pip install -r frontend/requirements.txt
```

### 5. Configure the frontend

Create your local environment file from the example:

```powershell
Copy-Item .env.example .env
```

The default configuration connects to the local backend:

```text
API_URL=http://127.0.0.1:8000
```

The `.env` file is excluded from version control. On Streamlit Community Cloud, configure `API_URL` in the app's Secrets settings instead.

### 6. Start the backend

From the project root, run:

```powershell
uvicorn backend.api.index:app --reload --port 8000
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### 7. Start the frontend

Open a second PowerShell terminal, navigate to the project root, activate the same virtual environment and run:

```powershell
.\.venv\Scripts\Activate.ps1

streamlit run .\frontend\app.py
```

The Streamlit application will open in your browser.

By default, the frontend connects to `http://127.0.0.1:8000`. To use another backend address, update `API_URL` in your local `.env` file.

The saved model and metadata are included in the repository, so you do not need to retrain the model to run the application.

## Project structure

```text
credit-insight-loan-default-risk/
|
|-- backend/
|   |-- api/
|   |   `-- index.py
|   |-- models/
|   |   |-- model_metadata.json
|   |   `-- xgb_loan_default_pipeline.joblib
|   |-- sample_profiles.json
|   |-- requirements.txt
|   `-- vercel.json
|
|-- frontend/
|   |-- app.py
|   `-- requirements.txt
|
|-- notebooks/
|   |-- loan_EDA.ipynb
|   |-- loan_preprocessing_features.ipynb
|   |-- loan_baseline_model.ipynb
|   |-- model_training.ipynb
|   |-- random_forest_model.ipynb
|   `-- final_model_evaluation.ipynb
|
|-- data/
|   `-- raw/
|       `-- application_train.csv  (download locally; not tracked)
|
|-- .env.example
|-- .gitignore
|-- requirements.txt
`-- README.md
```
The raw dataset and virtual environment are excluded from version control. The trained model, model metadata and demonstration profiles are included so the application can run without repeating the training process.

## Limitations and responsible use

There are important limitations to keep in mind when interpreting the results:

- The dataset contains historical applicant information. A model trained on historical records can reproduce patterns and biases present in those records.
- The current model uses application data only. It does not incorporate the additional credit-history tables available in the Home Credit competition dataset.
- The model's probability is an estimate, not a guarantee that an applicant will or will not experience payment difficulties.
- The selected 15% threshold affects the balance between false positives and false negatives. A different application may require a different threshold.
- The test metrics show that the model still makes a substantial number of incorrect predictions.
- The sample profiles are for demonstration and do not establish how the model would perform on new applicants in a live lending environment.

I built Credit Insight as a learning and portfolio project to explore machine learning, model evaluation and application development. It is not a validated credit-scoring product or a system for making real lending decisions.

## Possible improvements

There are several directions in which I would like to take the project further:

- Explore additional Home Credit datasets, particularly the credit-history tables.
- Improve the model's ability to identify positive cases without producing too many false positives.
- Evaluate model performance across relevant applicant groups.
- Add model interpretability so users can better understand which features influence individual predictions.
- Explore a more flexible applicant input workflow instead of relying only on predefined demonstration profiles.
- Improve the deployment and monitoring setup as the application develops.

## Acknowledgements

Thanks to my tutor and the **Tech4Youth Advanced ICT Skills Training Programme** at Roar Hub, University of Nigeria, Nsukka, for the learning opportunity and support.

Thanks also to Home Credit for making the dataset available through Kaggle.

## Author

**Oluebube Benedicta Ogbodo**

GitHub: [Ogbodo-Oluebube](https://github.com/Ogbodo-Oluebube)