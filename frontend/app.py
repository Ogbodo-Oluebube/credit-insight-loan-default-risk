
import os
from pathlib import Path
import pandas as pd
import requests
import streamlit as st
from dotenv import load_dotenv


load_dotenv(dotenv_path=Path(__file__).resolve().parents[1] / ".env")


API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000"
)

try:
    API_URL = st.secrets.get("API_URL", API_URL)
except (FileNotFoundError, KeyError):
    pass

API_URL = API_URL.rstrip("/")


st.set_page_config(
    page_title="Credit Insight",
    page_icon="C",
    layout="wide",
    initial_sidebar_state="collapsed"
)


st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

    :root {
        --ink: #17243a;
        --muted: #68758a;
        --paper: #f6f5f1;
        --panel: #ffffff;
        --line: #e5e7e5;
        --accent: #3730a3;
        --green: #237a59;
        --red: #a74444;
    }

    .stApp {
        background: var(--paper);
        color: var(--ink);
        font-family: 'DM Sans', sans-serif;
    }

    .block-container {
        max-width: 1180px;
        padding-top: 3.5rem;
        padding-bottom: 4rem;
    }

    h1, h2, h3 {
        font-family: 'Manrope', sans-serif !important;
        color: var(--ink) !important;
        letter-spacing: -0.04em;
    }

    .brand {
        font-family: 'Manrope', sans-serif;
        font-size: 0.78rem;
        font-weight: 800;
        letter-spacing: 0.16em;
        color: var(--accent);
        margin-bottom: 2.3rem;
    }

    .eyebrow {
        color: var(--accent);
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.13em;
        text-transform: uppercase;
        margin-bottom: 0.8rem;
    }

    .hero-title {
        font-family: 'Manrope', sans-serif;
        font-size: clamp(2.1rem, 5vw, 3.4rem);
        line-height: 1.12;
        font-weight: 800;
        letter-spacing: -0.06em;
        color: var(--ink);
        max-width: 750px;
    }

    .hero-copy {
        color: var(--muted);
        font-size: 1rem;
        line-height: 1.7;
        max-width: 690px;
        margin-top: 1rem;
    }

    .section-label {
        color: var(--muted);
        font-size: 0.7rem;
        font-weight: 700;
        letter-spacing: 0.12em;
        text-transform: uppercase;
    }

    .section-heading {
        color: var(--ink);
        font-family: 'Manrope', sans-serif;
        font-size: 1.2rem;
        font-weight: 700;
        margin: 0.55rem 0;
    }

    .section-copy {
        color: var(--muted);
        font-size: 0.9rem;
        line-height: 1.65;
    }

    .detail-label {
        color: var(--muted);
        font-size: 0.76rem;
        margin-bottom: 0.2rem;
    }

    .detail-value {
        color: var(--ink);
        font-size: 0.96rem;
        font-weight: 700;
        overflow-wrap: anywhere;
    }

    .score-label {
        color: var(--muted);
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.1em;
        text-transform: uppercase;
    }

    .score-value {
        font-family: 'Manrope', sans-serif;
        font-size: clamp(2.8rem, 5vw, 3.5rem);
        font-weight: 800;
        letter-spacing: -0.06em;
        color: var(--ink);
        line-height: 1.2;
        margin: 0.45rem 0 0.8rem;
    }

    .risk-higher,
    .risk-lower {
        display: inline-block;
        padding: 0.4rem 0.75rem;
        border-radius: 20px;
        font-size: 0.82rem;
        font-weight: 700;
    }

    .risk-higher {
        color: var(--red);
        background: #fbefed;
    }

    .risk-lower {
        color: var(--green);
        background: #eaf5ef;
    }

    .empty-state {
        background: #fafaf9;
        border: 1px dashed #d7dce5;
        border-radius: 12px;
        padding: 1.5rem;
        margin-top: 0.5rem;
    }

    .empty-state-score {
        font-family: 'Manrope', sans-serif;
        font-size: 3rem;
        font-weight: 800;
        letter-spacing: -0.06em;
        color: #a4aaba;
        line-height: 1.2;
        margin: 0.5rem 0;
    }

    .empty-state-heading {
        color: var(--ink);
        font-family: 'Manrope', sans-serif;
        font-size: 1rem;
        font-weight: 700;
        margin-top: 1.2rem;
        margin-bottom: 0.4rem;
    }

    .empty-state-copy {
        color: var(--muted);
        font-size: 0.86rem;
        line-height: 1.65;
    }

    .note {
        color: var(--muted);
        font-size: 0.8rem;
        line-height: 1.65;
    }

    .stApp [data-testid="stVerticalBlockBorderWrapper"] {
        background: var(--panel);
        border-color: var(--line);
        border-radius: 14px;
    }

    div.stButton > button {
        background: var(--accent);
        color: white;
        border: 1px solid var(--accent);
        border-radius: 8px;
        min-height: 2.8rem;
        font-weight: 700;
        transition: background 0.2s ease, transform 0.2s ease;
    }

    div.stButton > button:hover {
        background: #292477;
        border-color: #292477;
        color: white;
        transform: translateY(-1px);
    }

    div[data-testid="stSelectbox"] label {
        color: var(--ink);
        font-weight: 600;
    }

    div[data-testid="stMetric"] {
        background: #fafaf9;
        border: 1px solid var(--line);
        border-radius: 10px;
        padding: 0.9rem;
    }

    div[data-testid="stMetricLabel"] {
        color: var(--muted);
    }

    div[data-testid="stMetricValue"] {
        color: var(--ink);
        font-family: 'Manrope', sans-serif;
    }

    div[data-testid="stAlert"] {
        border-radius: 10px;
    }

    hr {
        border-color: var(--line);
    }

    @media (max-width: 700px) {
        .block-container {
            padding-top: 2.5rem;
        }

        .brand {
            margin-bottom: 2rem;
        }

        .hero-title {
            font-size: 2.2rem;
        }

        .empty-state {
            padding: 1.1rem;
        }
    }
</style>
""", unsafe_allow_html=True)


def get_api_data(endpoint):
    response = requests.get(
        f"{API_URL}/{endpoint}",
        timeout=15
    )
    response.raise_for_status()
    return response.json()


def request_prediction(profile_id):
    response = requests.post(
        f"{API_URL}/predict",
        json={"profile_id": profile_id},
        timeout=30
    )
    response.raise_for_status()

    prediction = response.json()

    required_fields = {
        "profile_id",
        "prediction",
        "predicted_class",
        "risk_category",
        "default_probability",
        "default_probability_percentage",
        "decision_threshold"
    }

    if not isinstance(prediction, dict):
        raise ValueError("Invalid prediction response.")

    if not required_fields.issubset(prediction):
        raise ValueError("Incomplete prediction response.")

    if prediction["profile_id"] != profile_id:
        raise ValueError("Prediction profile does not match.")

    numeric_fields = (
        "default_probability",
        "default_probability_percentage",
        "decision_threshold"
    )

    if any(
        not isinstance(prediction[field], (int, float))
        or isinstance(prediction[field], bool)
        for field in numeric_fields
    ):
        raise ValueError("Invalid prediction values.")

    if not (
        0 <= prediction["default_probability"] <= 1
        and 0 <= prediction["default_probability_percentage"] <= 100
        and 0 <= prediction["decision_threshold"] <= 1
    ):
        raise ValueError("Prediction values are outside valid ranges.")

    if type(prediction["predicted_class"]) is not int or prediction["predicted_class"] not in (0, 1):
        raise ValueError("Invalid predicted class.")

    if not all(
        isinstance(prediction[field], str)
        for field in ("prediction", "risk_category")
    ):
        raise ValueError("Invalid prediction labels.")

    return prediction


def show_section_intro(label, heading, description):
    st.markdown(
        f"""
        <div class="section-label">{label}</div>
        <div class="section-heading">{heading}</div>
        <div class="section-copy">{description}</div>
        """,
        unsafe_allow_html=True
    )


def format_amount(value):
    if value is None:
        return "Not available"

    return f"{value:,.0f}"


def format_detail(value):
    if value is None or value == "":
        return "Not available"

    return str(value).replace("_", " ").title()


def show_detail(label, value):
    st.markdown(
        f"""
        <div class="detail-label">{label}</div>
        <div class="detail-value">{format_detail(value)}</div>
        """,
        unsafe_allow_html=True
    )


def show_empty_prediction():
    st.markdown(
        """
        <div class="empty-state">
            <div class="score-label">PREDICTION SUMMARY</div>
            <div class="empty-state-score">&mdash;</div>
            <div class="empty-state-copy">
                No assessment has been generated for this applicant yet.
            </div>
            <div class="empty-state-heading">
                Ready to assess this applicant?
            </div>
            <div class="empty-state-copy">
                Run the model to see its estimated probability of payment
                difficulty and the classification produced using the
                selected decision threshold.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )



@st.fragment
def render_prediction_section(profile_id):
    with st.container(border=True):
        show_section_intro(
            "02 / PREDICTION",
            "Run the assessment",
            "Request a prediction using the selected applicant's complete "
            "set of 120 model features."
        )

        st.write("")

        if st.button(
            "Assess selected applicant",
            use_container_width=True,
            key="assess_selected_applicant"
        ):
            # Remove any previous result before starting a new assessment.
            st.session_state.pop("prediction", None)
            st.session_state.pop("prediction_profile_id", None)

            try:
                with st.spinner("Assessing applicant..."):
                    prediction = request_prediction(profile_id)

                st.session_state["prediction"] = prediction
                st.session_state["prediction_profile_id"] = profile_id

            except (requests.RequestException, ValueError):
                st.error(
                    "The assessment could not be completed. "
                    "Please check your connection and try again."
                )

        result = st.session_state.get("prediction")
        result_profile_id = st.session_state.get(
            "prediction_profile_id"
        )

        if result and result_profile_id == profile_id:
            st.divider()

            result_left, result_right = st.columns([1, 1.2])

            with result_left:
                st.markdown(
                    '<div class="score-label">'
                    'ESTIMATED DEFAULT PROBABILITY'
                    '</div>',
                    unsafe_allow_html=True
                )

                st.markdown(
                    f'<div class="score-value">'
                    f'{result["default_probability_percentage"]:.2f}%'
                    f'</div>',
                    unsafe_allow_html=True
                )

                risk_class = (
                    "risk-higher"
                    if result["predicted_class"] == 1
                    else "risk-lower"
                )

                st.markdown(
                    f'<span class="{risk_class}">'
                    f'{result["risk_category"]}'
                    f'</span>',
                    unsafe_allow_html=True
                )

            with result_right:
                st.markdown("**Model assessment**")
                st.write(result["prediction"])

                st.progress(
                    min(max(result["default_probability"], 0.0), 1.0)
                )

                st.caption(
                    f"Classification threshold: "
                    f"{result['decision_threshold']:.0%}"
                )

                st.markdown(
                    '<div class="note">'
                    'Scores at or above the threshold are classified '
                    'as potential payment difficulty. Scores below it '
                    'are classified as lower predicted risk.'
                    '</div>',
                    unsafe_allow_html=True
                )

        else:
            show_empty_prediction()



# Page introduction
st.markdown(
    '<div class="brand">CREDIT / INSIGHT</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="eyebrow">LOAN DEFAULT RISK EXPLORER</div>
<div class="hero-title">Understand the risk behind a loan.</div>
<div class="hero-copy">
    Explore sample loan applicant profiles, review their financial
    information and see how a machine learning model estimates
    the possibility of payment difficulty.
</div>
""", unsafe_allow_html=True)

st.write("")
st.write("")


# Retrieve the information needed for the dashboard.
try:
    get_api_data("health")
    profiles = get_api_data("profiles")
    model_info = get_api_data("model-info")
    comparison = get_api_data("profile-comparison")
    api_available = True

except requests.RequestException:
    api_available = False
    profiles = []
    model_info = None
    comparison = []


if not api_available:
    st.error(
        "The prediction service is unavailable. "
        "Start the API server and refresh this page."
    )

elif not profiles:
    st.warning("No demonstration applicant profiles are available.")

else:
    profile_names = {
        profile["profile_id"]: profile["profile_name"]
        for profile in profiles
    }

    with st.container(border=True):
        show_section_intro(
            "01 / APPLICANT SELECTION",
            "Explore an applicant",
            "Choose a sample profile to view its information before "
            "requesting a prediction."
        )

        st.write("")

        selected_id = st.selectbox(
            "Applicant profile",
            options=list(profile_names.keys()),
            format_func=lambda profile_id: profile_names[profile_id],
            key="selected_profile_id"
        )


        # Clear the previous assessment when the selected applicant changes.
        previous_profile_id = st.session_state.get(
            "assessment_selected_profile_id"
        )

        if previous_profile_id != selected_id:
            st.session_state.pop("prediction", None)
            st.session_state.pop("prediction_profile_id", None)

            st.session_state["assessment_selected_profile_id"] = selected_id


        selected_profile = next(
            profile for profile in profiles
            if profile["profile_id"] == selected_id
        )

        details = selected_profile["applicant_details"]

        st.caption(
            "The information below belongs to the selected demonstration profile."
        )

        st.divider()

        st.markdown("**Applicant overview**")

        overview_columns = st.columns(4)

        overview_items = [
            ("Age", f"{details['age']} years"),
            ("Contract type", details["contract_type"]),
            ("Employment", details["employment_status"]),
            (
                "Work experience",
                (
                    f"{details['employment_duration_years']} years"
                    if details["employment_duration_years"] is not None
                    else "Not available"
                )
            )
        ]

        for column, (label, value) in zip(
            overview_columns,
            overview_items
        ):
            with column:
                show_detail(label, value)

        st.write("")

        detail_columns = st.columns(4)

        personal_items = [
            ("Income type", details["income_type"]),
            ("Education", details["education"]),
            ("Family status", details["family_status"]),
            ("Housing", details["housing_type"]),
            ("Occupation", details["occupation"]),
            ("Family members", details["family_members"]),
            ("Children", details["children"]),
            ("Owns a car", details["owns_car"])
        ]

        for column, (label, value) in zip(
            detail_columns,
            personal_items
        ):
            with column:
                show_detail(label, value)

        st.write("")
        st.divider()

        st.markdown("**Financial snapshot**")
        st.caption(
            "Amounts are shown in the source dataset's units, "
            "not as a stated real-world currency."
        )

        financial_columns = st.columns(4)

        financial_items = [
            ("Total income", format_amount(details["income"])),
            ("Credit amount", format_amount(details["credit_amount"])),
            ("Annuity", format_amount(details["annuity"])),
            ("Goods price", format_amount(details["goods_price"]))
        ]

        for column, (label, value) in zip(
            financial_columns,
            financial_items
        ):
            with column:
                show_detail(label, value)

        if details["income"] is not None and details["income"] > 0:
            credit_multiple = (
                details["credit_amount"] / details["income"]
            )

            st.write("")
            st.metric(
                "Credit-to-income multiple",
                f"{credit_multiple:.2f}x",
                help=(
                    "Credit amount divided by total income. "
                    "This is a descriptive ratio, not an affordability assessment."
                )
            )

    st.write("")

    # Isolated assessment section.
    render_prediction_section(selected_id)

    st.write("")

    # Model performance.
    with st.container(border=True):
        show_section_intro(
            "03 / MODEL PERFORMANCE",
            "How did the model perform?",
            "Evaluation results from the held-out test dataset. "
            "These metrics describe overall model performance, "
            "not the selected applicant."
        )

        st.write("")

        metrics = model_info["test_metrics"]

        metric_columns = st.columns(5)

        metric_items = [
            (
                "Precision",
                metrics["precision"],
                "Of flagged cases, how many were positive."
            ),
            (
                "Recall",
                metrics["recall"],
                "Share of positive cases detected."
            ),
            (
                "F1-score",
                metrics["f1_score"],
                "Balance between precision and recall."
            ),
            (
                "ROC-AUC",
                metrics["roc_auc"],
                "Ability to distinguish the two classes."
            ),
            (
                "PR-AUC",
                metrics["pr_auc"],
                "Precision-recall performance."
            )
        ]

        for column, (label, value, help_text) in zip(
            metric_columns,
            metric_items
        ):
            with column:
                st.metric(
                    label,
                    f"{value:.3f}",
                    help=help_text
                )

        st.write("")

        model_columns = st.columns(3)

        with model_columns[0]:
            st.markdown("**Algorithm**")
            st.write(model_info["model_name"])

        with model_columns[1]:
            st.markdown("**Input features**")
            st.write(f"{model_info['feature_count']} features")

        with model_columns[2]:
            st.markdown("**Decision threshold**")
            st.write(
                f"{model_info['classification_threshold']:.0%}"
            )

    st.write("")

    # Compare the sample profiles.
    with st.container(border=True):
        show_section_intro(
            "04 / PROFILE COMPARISON",
            "Compare predicted probabilities",
            "See how the model scores differ across the three "
            "demonstration applicants."
        )

        st.write("")

        comparison_frame = pd.DataFrame(comparison)

        chart_data = comparison_frame[
            ["profile_name", "default_probability_percentage"]
        ].set_index("profile_name")

        chart_data = chart_data.rename(
            columns={
                "default_probability_percentage":
                    "Estimated default probability (%)"
            }
        )

        st.bar_chart(
            chart_data,
            height=280
        )

        st.caption(
            "These are model estimates for demonstration profiles, "
            "not verified outcomes."
        )

    st.write("")

    # Project limitations.
    with st.container(border=True):
        show_section_intro(
            "ABOUT THIS PROJECT",
            "A machine learning demonstration",
            "Credit Insight uses an XGBoost binary classification pipeline "
            "trained on the Home Credit application dataset."
        )

        st.divider()

        st.markdown("""
        **How to interpret the output**

        - The probability is the model's estimated score for the payment-difficulty class.
        - The 15% threshold converts that score into a binary prediction.
        - A lower predicted risk does not guarantee repayment.
        - A higher predicted risk does not prove that an applicant will default.
        """)

        st.divider()

        st.markdown(
            """
            <div class="note">
    I built Credit Insight to explore how machine learning can identify
    patterns linked to loan repayment difficulty. The profiles here are
    sample records from the Home Credit dataset, and the results are
    estimates from my trained XGBoost model. This project is for learning
    and demonstration; it is not designed to make lending decisions
    about real applicants.
</div>
            """,
            unsafe_allow_html=True
        )


st.write("")
st.divider()

footer_left, footer_right = st.columns(2)

with footer_left:
    st.markdown(
        '<div class="note">CREDIT / INSIGHT &middot; MACHINE LEARNING PROJECT</div>',
        unsafe_allow_html=True
    )

with footer_right:
    st.markdown(
        '<div class="note" style="text-align: right;">'
        'Predictions are estimates, not guarantees.'
        '</div>',
        unsafe_allow_html=True
    )
