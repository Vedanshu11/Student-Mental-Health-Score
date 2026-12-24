import os

import requests
import streamlit as st


API_URL = os.getenv("MENTAL_HEALTH_API_URL", "https://student-mental-health-score-q638.onrender.com")

st.set_page_config(
    page_title="Student Mental Health Predictor",
    page_icon=":brain:",
    layout="wide",
)

st.title("Student Mental Health Predictor")
st.write("Enter student lifestyle and academic details to estimate a mental health score.")

with st.sidebar:
    st.header("API Settings")
    api_url = st.text_input(
        "FastAPI URL",
        value=API_URL,
        help="The base URL of the running FastAPI server.",
    ).rstrip("/")
    st.caption("Start the API with: `python -m uvicorn main:app --reload`")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Personal Details")
    age = st.number_input("Age", min_value=10, max_value=100, value=21)
    gender = st.selectbox("Gender", ["Male", "Female"])
    country = st.text_input("Country", value="India")
    academic_level = st.selectbox(
        "Academic Level",
        ["Graduate", "High School", "Undergraduate", "Postgraduate"],
    )
    stress_level = st.selectbox("Stress Level", ["Low", "Moderate", "High"])

with col2:
    st.subheader("Lifestyle and Study")
    most_used_platform = st.selectbox(
        "Most Used Social Media Platform",
        ["YouTube", "X", "Instagram", "TikTok", "WhatsApp", "Facebook", "Snapchat"],
    )
    avg_daily_hours = st.slider(
        "Average Daily Social Media Hours",
        min_value=0.0,
        max_value=24.0,
        value=4.5,
        step=0.1,
    )
    daily_unlocks = st.number_input(
        "Daily Phone Unlocks",
        min_value=0,
        value=60,
        step=1,
    )
    study_hours = st.slider(
        "Daily Study Hours",
        min_value=0.0,
        max_value=24.0,
        value=3.0,
        step=0.1,
    )
    physical_activity_hours = st.slider(
        "Daily Physical Activity Hours",
        min_value=0.0,
        max_value=24.0,
        value=1.0,
        step=0.1,
    )
    sleep_hours = st.slider(
        "Sleep Hours Per Night",
        min_value=0.0,
        max_value=24.0,
        value=7.0,
        step=0.1,
    )

if st.button("Predict Mental Health Score", type="primary", use_container_width=True):
    payload = {
        "age": age,
        "gender": gender,
        "country": country,
        "academic_level": academic_level,
        "most_used_platform": most_used_platform,
        "avg_daily_hours": avg_daily_hours,
        "daily_unlocks": daily_unlocks,
        "study_hours": study_hours,
        "physical_activity_hours": physical_activity_hours,
        "sleep_hours_per_night": sleep_hours,
        "stress_level": stress_level,
    }

    try:
        response = requests.post(
            f"{api_url}/predict",
            json=payload,
            timeout=10,
        )
        response.raise_for_status()
        score = response.json()["predicted_mental_health_score"]

        st.success("Prediction completed")
        st.metric("Predicted Mental Health Score", score)
        if score > 70:
            st.info(
                "This is a higher model estimate and may reflect positive "
                "wellbeing indicators. Keep up the habits that support you."
            )
        else:
            st.info(
                "This result may point to areas where extra support or self-care "
                "could help. If you're concerned, consider talking with someone "
                "you trust or a qualified professional."
            )
        st.caption("This score is an estimate, not a diagnosis.")
    except requests.exceptions.ConnectionError:
        st.error(
            "Cannot connect to the API. Make sure FastAPI is running and the API URL is correct."
        )
    except requests.exceptions.Timeout:
        st.error("The API request timed out.")
    except requests.exceptions.HTTPError as exc:
        detail = exc.response.json().get("detail", exc.response.text)
        st.error(f"The API returned an error: {detail}")
    except (requests.exceptions.RequestException, KeyError, ValueError) as exc:
        st.error(f"Could not process the prediction response: {exc}")
