
import json
from pathlib import Path

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


ROOT_DIR = Path(__file__).resolve().parents[2]
MODEL_DIR = ROOT_DIR / "models"
BACKEND_DIR = ROOT_DIR / "backend"

model = joblib.load(MODEL_DIR / "xgb_loan_default_pipeline.joblib")

with open(MODEL_DIR / "model_metadata.json", encoding="utf-8") as file:
    model_info = json.load(file)

with open(BACKEND_DIR / "sample_profiles.json", encoding="utf-8") as file:
    applicant_profiles = json.load(file)


feature_names = model_info["input_features"]
default_class = model_info["positive_class"]
decision_threshold = model_info["classification_threshold"]
default_class_position = list(model.classes_).index(default_class)


app = FastAPI(
    title="Loan Default Prediction API",
    description=(
        "A machine learning API for exploring predicted "
        "loan repayment difficulty."
    ),
    version="1.0.0"
)


class ApplicantRequest(BaseModel):
    profile_id: int


def get_applicant(profile_id):
    return next(
        (
            applicant for applicant in applicant_profiles
            if applicant["profile_id"] == profile_id
        ),
        None
    )


def clean_value(value):
    if pd.isna(value):
        return None

    if hasattr(value, "item"):
        return value.item()

    return value


def build_applicant_summary(applicant_data):
    age_in_years = round(abs(applicant_data["DAYS_BIRTH"]) / 365.25)

    employment_days = applicant_data["DAYS_EMPLOYED"]

    if employment_days == 365243:
        employment_duration = None
        employment_status = "Not currently employed"
    else:
        employment_duration = round(
            abs(employment_days) / 365.25,
            1
        )
        employment_status = "Currently employed"

    return {
        "contract_type": clean_value(
            applicant_data["NAME_CONTRACT_TYPE"]
        ),
        "age": age_in_years,
        "employment_duration_years": employment_duration,
        "employment_status": employment_status,
        "income": clean_value(applicant_data["AMT_INCOME_TOTAL"]),
        "credit_amount": clean_value(applicant_data["AMT_CREDIT"]),
        "annuity": clean_value(applicant_data["AMT_ANNUITY"]),
        "goods_price": clean_value(applicant_data["AMT_GOODS_PRICE"]),
        "children": clean_value(applicant_data["CNT_CHILDREN"]),
        "family_members": clean_value(applicant_data["CNT_FAM_MEMBERS"]),
        "income_type": clean_value(
            applicant_data["NAME_INCOME_TYPE"]
        ),
        "education": clean_value(
            applicant_data["NAME_EDUCATION_TYPE"]
        ),
        "family_status": clean_value(
            applicant_data["NAME_FAMILY_STATUS"]
        ),
        "housing_type": clean_value(
            applicant_data["NAME_HOUSING_TYPE"]
        ),
        "occupation": clean_value(
            applicant_data["OCCUPATION_TYPE"]
        ),
        "owns_car": clean_value(
            applicant_data["FLAG_OWN_CAR"]
        ),
        "owns_property": clean_value(
            applicant_data["FLAG_OWN_REALTY"]
        )
    }


def predict_applicant(applicant):
    applicant_data = applicant["applicant_data"]

    missing_features = [
        name for name in feature_names
        if name not in applicant_data
    ]

    if missing_features:
        raise HTTPException(
            status_code=500,
            detail=(
                "The selected profile does not contain "
                "all required model features."
            )
        )

    applicant_record = pd.DataFrame(
        [{name: applicant_data[name] for name in feature_names}]
    )

    probabilities = model.predict_proba(applicant_record)[0]
    default_probability = float(
        probabilities[default_class_position]
    )

    is_higher_risk = default_probability >= decision_threshold

    return {
        "profile_id": applicant["profile_id"],
        "profile_name": applicant["profile_name"],
        "prediction": (
            "Potential payment difficulty"
            if is_higher_risk
            else "No potential payment difficulty detected"
        ),
        "predicted_class": int(
            default_class if is_higher_risk else 0
        ),
        "risk_category": (
            "Higher predicted risk"
            if is_higher_risk
            else "Lower predicted risk"
        ),
        "default_probability": round(default_probability, 4),
        "default_probability_percentage": round(
            default_probability * 100,
            2
        ),
        "decision_threshold": decision_threshold
    }


@app.get("/")
def home():
    return {
        "message": "Loan Default Prediction API",
        "documentation": "/docs",
        "status": "running"
    }


@app.get("/health", operation_id="check_api_status")
def check_status():
    return {
        "status": "healthy",
        "model": model_info["model_name"]
    }


@app.get("/profiles")
def list_applicants():
    return [
        {
            "profile_id": applicant["profile_id"],
            "profile_name": applicant["profile_name"],
            "applicant_details": build_applicant_summary(
                applicant["applicant_data"]
            )
        }
        for applicant in applicant_profiles
    ]


@app.get("/model-info")
def get_model_info():
    return {
        "model_name": model_info["model_name"],
        "model_type": model_info["model_type"],
        "feature_count": len(feature_names),
        "classification_threshold": decision_threshold,
        "positive_class": default_class,
        "test_metrics": model_info["test_metrics"]
    }


@app.get("/profile-comparison")
def compare_profiles():
    return [
        {
            "profile_id": result["profile_id"],
            "profile_name": result["profile_name"],
            "default_probability_percentage": (
                result["default_probability_percentage"]
            )
        }
        for result in (
            predict_applicant(applicant)
            for applicant in applicant_profiles
        )
    ]


@app.post("/predict")
def assess_applicant(request: ApplicantRequest):
    selected_applicant = get_applicant(request.profile_id)

    if selected_applicant is None:
        raise HTTPException(
            status_code=404,
            detail="The selected applicant profile does not exist."
        )

    return predict_applicant(selected_applicant)
