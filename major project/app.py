import streamlit as st
from passlib.context import CryptContext
from streamlit_option_menu import option_menu
import pandas as pd
import json
import matplotlib.pyplot as plt
from collections import Counter
import db_utils

# IMPORTS FOR PREDICTION MODELS
from diabates import diabates
from heart_disease import heart_disease
from hypertension import hypertension
from stroke import stroke
from lung import lung

# IMPORTS FOR VALIDATION MODULES
from validation import validation # This import seems to be unused but kept for consistency
from validations.diabetic_validation import dvalidation,derror
from validations.heart_validation import hvalidation,herror
from validations.hypertension_validation import hyvalidation,hyerror
from validations.stroke_validation import stvalidation,serror
from validations.lung_validation import luvalidation,luerror

st.set_page_config(layout="wide") # Set page layout to wide

# Read and inject custom CSS (general styles)
# Updated path for style.css
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Inject CSS for background image specifically for this page
st.markdown("""
<style>
    /* Ensure background image covers the entire viewport */
    html, body, .stApp {
        background-image: url('background.avif'); /* Path to your image */
        background-size: cover; /* Cover the entire element */
        background-position: center; /* Center the image */
        background-repeat: no-repeat; /* Do not repeat the image */
        background-attachment: fixed; /* Keep image fixed when scrolling */
        background-color: #D8BFD8; /* Fallback color - Soft Purple */
    }
    .main .block-container {
        background-color: rgba(255, 255, 255, 0.85); /* Slightly transparent white background for content */
        border-radius: 0.5em;
        margin-top: 1rem;
    }
    /* CSS Test Class (if still needed, otherwise remove) */
    .css-test-marker {
        background-color: red !important;
        color: white !important;
        padding: 10px;
        margin: 10px 0;
        text-align: center;
        font-weight: bold;
    }
    .login-container {
        display: flex;
        justify-content: center;
        align-items: center;
        flex-direction: column;
        height: 100%; /* Take full height to allow vertical centering */
        width: 100%; /* Explicitly set width to 100% */
        max-width: 100%; /* Ensure it doesn't exceed parent width */
    }
    .history-record-box {
        border: 1px solid #ccc;
        border-radius: 8px;
        padding: 15px;
        margin-bottom: 10px;
        background-color: #F5DEB3; /* Skin color background */
        box-shadow: 2px 2px 8px rgba(0, 0, 0, 0.1);
    }
    /* Custom CSS to enforce width for tabs and inputs within login-container */
    .login-container .stTabs [data-testid="stVerticalTabs"] {
        width: 100% !important;
    }
    .login-container .stTabs [data-testid="stTab"] {
        flex-grow: 1 !important;
        width: 100% !important;
    }
    .login-container .stTextInput > div > div,
    .login-container .stSelectbox > div > div {
        width: 100% !important;
    }
    .login-container .stTextInput,
    .login-container .stSelectbox {
        width: 100% !important;
    }
</style>
""", unsafe_allow_html=True)

# Hide the default Streamlit sidebar initially
st.markdown("""
<style>
    section[data-testid="stSidebar"] {
        display: none !important;
    }
</style>
""", unsafe_allow_html=True)


# FIX: Use pbkdf2_sha256 (safe and Windows-friendly)
pwd_context = CryptContext(
    schemes=["pbkdf2_sha256"],
    deprecated="auto"
)

def hash_password(password):
    return pwd_context.hash(password)

def verify_password(password, hashed):
    return pwd_context.verify(password, hashed)

# -------------------------
# USER DATABASE HANDLING (using db_utils)
# -------------------------
def create_user(username, name, email, password):
    print(f"Attempting to create user: {username}, {name}, {email}...")
    hashed = pwd_context.hash(password)
    success, message = db_utils.add_user(username, name, email, hashed)
    if success:
        print(f"User {username} created and saved to DB.")
        return True, None
    else:
        print(f"Registration failed for {username}: {message}")
        return False, message

def authenticate(username, password):
    print(f"Attempting to authenticate user: {username}...")
    success, data_or_message = db_utils.get_user(username)

    if not success: # User not found or DB error
        print(f"Authentication failed for {username}: {data_or_message}")
        return None

    user_data = data_or_message # If success, data_or_message is user_data
    if pwd_context.verify(password, user_data["password"]):
        print(f"Password verified for {username}.")
        return user_data
    print(f"Password verification failed for {username}.")
    return None

# -------------------------
# SESSION INITIALISATION
# -------------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""
if "name" not in st.session_state:
    st.session_state.name = ""
if "email" not in st.session_state: # Add email to session state
    st.session_state.email = ""
if "user_id" not in st.session_state:
    st.session_state.user_id = None
if "current_page" not in st.session_state:
    st.session_state.current_page = "login" # 'login', 'prediction', 'history', 'admin_login', 'admin_register', 'admin_dashboard'
if "is_admin" not in st.session_state:
    st.session_state.is_admin = False
if "admin_logged_in" not in st.session_state:
    st.session_state.admin_logged_in = False
if "admin_username" not in st.session_state:
    st.session_state.admin_username = ""
if "admin_name" not in st.session_state:
    st.session_state.admin_name = ""
if "admin_email" not in st.session_state:
    st.session_state.admin_email = ""
if "admin_id" not in st.session_state:
    st.session_state.admin_id = None

# -------------------------
# PROCESS PREDICTION RESULT (from main_1.py)
# -------------------------
def process_prediction_result(prediction_type, result, input_data_dict):
    """
    Processes the prediction result, displays visualizations, saves history, and shows success message.
    """
    all_predictions = [item[0] for item in result]
    accuracy = [item[1] for item in result]
    algo = ['Decision Tree', 'KNN', 'Logistic Regression', 'Naive Bayes', 'Random Forest']

    # Determine the final prediction
    final_prediction = Counter(all_predictions).most_common(1)[0][0].upper()
    max_confidence = max(accuracy) if accuracy else 0.0

    # Create the plot
    fig, ax = plt.subplots(figsize=(10, 6))

    # --- Improved Charting Logic ---
    bar_colors = []
    for pred in all_predictions:
        if "no" in pred.lower() or "not" in pred.lower():
            bar_colors.append('#5cb85c') # green for negative
        else:
            bar_colors.append('#d9534f') # red for positive

    bars = ax.bar(algo, accuracy, color=bar_colors)

    # --- Add Labels and Title for Clarity ---
    ax.set_ylabel('Confidence Score', fontsize=12)
    ax.set_title(f'Prediction Analysis for {prediction_type}', fontsize=16)
    ax.set_xticklabels(algo, rotation=45, ha="right")
    ax.set_ylim(0, 101)

    # --- Create a clean legend ---
    from matplotlib.lines import Line2D
    legend_elements = [
        Line2D([0], [0], color='#d9534f', lw=4, label='Positive Prediction'),
        Line2D([0], [0], color='#5cb85c', lw=4, label='Negative Prediction')
    ]
    ax.legend(handles=legend_elements, loc='best')

    plt.tight_layout() # Adjust layout

    # --- Display Results ---
    st.success(f"Final Prediction: {final_prediction}")
    st.pyplot(fig)

    # --- Save to History ---
    db_utils.save_prediction_history(
        user_id=st.session_state.user_id,
        prediction_type=prediction_type,
        input_data=json.dumps(input_data_dict),
        prediction_result=final_prediction,
        confidence=max_confidence
    )

# -------------------------
# HISTORY PAGE CONTENT (from history.py)
# -------------------------
def history_page():
    st.title(f"Prediction History for {st.session_state.name}")

    user_id = st.session_state.user_id
    success, history_data = db_utils.get_user_history(user_id)

    if success and history_data:
        df = pd.DataFrame(history_data)
        df['timestamp'] = pd.to_datetime(df['timestamp']).dt.strftime('%Y-%m-%d %H:%M:%S')

        st.subheader("Your Recent Predictions")
        for i, record in df.iterrows():
            st.markdown(f'<div class="history-record-box">', unsafe_allow_html=True)
            st.markdown(f"**Prediction Type:** {record['prediction_type']}")
            st.markdown(f"**Result:** {record['prediction_result']} (Confidence: {record['confidence']:.2f})")
            st.markdown(f"**Date:** {record['timestamp']}")
            st.markdown("<hr>", unsafe_allow_html=True) # Add a separator line
            with st.expander("View Input Data"):
                st.json(json.loads(record['input_data']))
            st.markdown("</div>", unsafe_allow_html=True)
    else:
        st.info("You don't have any prediction history yet.")

    # Add a button to go back to the prediction page
    if st.button("Back to Prediction Page", key="back_to_prediction_btn"):
        st.session_state.current_page = "prediction"
        st.rerun()

# -------------------------
# MAIN PREDICTION PAGE CONTENT (from main_1.py)
# -------------------------
def prediction_page():
    if st.session_state.get("just_logged_in"):
        st.success(f"Welcome back, {st.session_state.name}!")
        st.session_state.just_logged_in = False  # Reset the flag

    # Header buttons for Logout and History
    col1, col2, col3 = st.columns([1, 4, 1])

    with col1:
        if st.button("Logout", key="header_logout_btn_pred"):
            st.session_state.logged_in = False
            st.session_state.username = ""
            st.session_state.name = ""
            st.session_state.email = ""
            if 'user_id' in st.session_state:
                del st.session_state.user_id
            st.session_state.current_page = "login"
            st.rerun() # Use st.rerun() to force an immediate rerun of the script

    with col3:
        if st.button("History", key="header_history_btn_pred"):
            st.session_state.current_page = "history"
            st.rerun() # Use st.rerun() to force an immediate rerun of the script

    st.title("Multiple Disease Prediction System")

    selected = option_menu('Prediction Models',
                          ['Diabetes Prediction', 'Heart Disease Prediction', 'Hypertension Prediction',
                           'Stroke Prediction', 'Lung Cancer Prediction'],
                          icons=['activity', 'heart', 'align-center', 'kanban', 'hospital'],
                          menu_icon="cast", default_index=0, orientation="horizontal")

    # --- Diabetes Prediction Section ---
    if (selected == 'Diabetes Prediction'):
        st.title('Diabetes Prediction using ML')
        with st.expander("Enter Patient Details for Diabetes Prediction"):
            col1, col2, col3 = st.columns(3)

            with col1:
                Age = st.number_input('Age of the Patient', min_value=1, max_value=110, value=25)

            with col2:
                Gender = st.selectbox('Gender of the Patient', ('Male', 'Female'))

            with col3:
                BMI = st.number_input('Body Mass Index', min_value=18.5, max_value=70.0, value=25.0, format="%.2f")

            with col1:
                Blood_Pressure = st.selectbox('Does the patient have high blood pressure?', ('Yes', 'No'))

            with col2:
                FBS = st.number_input('Fasting Blood Sugar (mg/dL)', min_value=70, max_value=300, value=100)

            with col3:
                HbA1c = st.number_input('Hemoglobin A1c (HbA1c)', min_value=2.5, max_value=8.0, value=5.0, format="%.2f")

            with col1:
                Family_History_of_Diabetes = st.selectbox('Family history of diabetes?', ('Yes', 'No'))

            with col2:
                Smoking = st.selectbox('Does the person smoke?', ('Yes', 'No'))

            with col3:
                Diet = st.selectbox('Diet of the patient', ('Healthy', 'Poor'))

            with col1:
                Exercise = st.selectbox('How regular the person does exercise?', ('Regular', 'No'))

            if st.button('Diabetes Test Result', key='diabetes_test_button'):
                with st.spinner("Loading..."):
                    Gender_val = 1 if Gender == 'Male' else 0
                    Blood_Pressure_val = 1 if Blood_Pressure == 'Yes' else 0
                    Family_History_of_Diabetes_val = 1 if Family_History_of_Diabetes == 'Yes' else 0
                    Smoking_val = 1 if Smoking == 'Yes' else 0
                    Diet_val = 1 if Diet == 'Healthy' else 0
                    Exercise_val = 1 if Exercise == 'Regular' else 0

                    if dvalidation(str(Age),str(Gender_val),str(BMI),str(Blood_Pressure_val) ,str(FBS), str(HbA1c) ,str(Family_History_of_Diabetes_val), str(Smoking_val) , str(Diet_val), str(Exercise_val)):
                        result=diabates([int(Age),Gender_val,float(BMI), Blood_Pressure_val, float(FBS), float(HbA1c), Family_History_of_Diabetes_val, Smoking_val, Diet_val, Exercise_val])
                        input_data_dict = {
                            "Age": Age, "Gender": Gender, "BMI": BMI, "Blood_Pressure": Blood_Pressure,
                            "FBS": FBS, "HbA1c": HbA1c, "Family_History_of_Diabetes": Family_History_of_Diabetes,
                            "Smoking": Smoking, "Diet": Diet, "Exercise": Exercise
                        }
                        process_prediction_result("Diabetes", result, input_data_dict)
                    else:
                        for i in derror:
                            st.error(i)

    # --- Heart Disease Prediction Section ---
    if (selected == 'Heart Disease Prediction'):
        st.title('Heart Disease Prediction using ML')
        with st.expander("Enter Patient Details for Heart Disease Prediction"):
            col1, col2, col3 = st.columns(3)

            with col1:
                age = st.number_input('Age', min_value=1, max_value=110, value=50)
            with col2:
                sex = st.selectbox('Sex', ('Male', 'Female'))
            with col3:
                cp = st.selectbox('Chest Pain stages', ( 'Silent Heart Disease','Angina','Acute Coronary Syndrome','Chronic Heart Failure'))
            with col1:
                trestbps = st.number_input('Resting Blood Pressure in mg/dl', min_value=80, max_value=180, value=120)
            with col2:
                chol = st.number_input('Serum Cholestoral in mg/dl', min_value=160, max_value=300, value=200)
            with col3:
                fbs = st.selectbox('Fasting Blood Sugar > 120 mg/dl', ('True', 'False'))
            with col1:
                restecg = st.selectbox('Resting Electrocardiographic (ECG or EKG) results', ('Normal', 'ST-T wave abnormality', 'Probable or definite left ventricular hypertrophy'))
            with col2:
                thalach = st.number_input('Maximum Heart Rate achieved', min_value=60, max_value=220, value=150)
            with col3:
                exang = st.selectbox('Exercise Induced Angina', ('Yes', 'No'))
            with col1:
                oldpeak = st.number_input('ST depression induced by exercise', min_value=0.0, max_value=3.5, value=1.0, format="%.2f")
            with col2:
                slope = st.selectbox('Slope of the peak exercise ST segment', ('Upsloping', 'Flat', 'Downsloping'))
            with col3:
                ca = st.selectbox('Major vessels colored by flourosopy', ('Coronary Arteries', 'Aorta', 'Pulmonary Arteries', 'Peripheral Arteries'))
            with col1:
                thal = st.selectbox('Thalassemia', ('Normal', 'Fixed defect', 'Reversible defect'))

            if st.button('Heart Disease Test Result', key='heart_test_button'):
                with st.spinner("Loading..."):
                    sex_val = 1 if sex == 'Male' else 0
                    cp_val = {'Silent Heart Disease':0,'Angina':1,'Acute Coronary Syndrome':2,'Chronic Heart Failure':3}[cp]
                    fbs_val = 1 if fbs == 'True' else 0
                    restecg_val = {'Normal':0, 'ST-T wave abnormality':1, 'Probable or definite left ventricular hypertrophy':2}[restecg]
                    exang_val = 1 if exang == 'Yes' else 0
                    slope_val = {'Upsloping':0, 'Flat':1, 'Downsloping':2}[slope]
                    ca_val = {'Coronary Arteries':0,'Aorta':1,'Pulmonary Arteries':2,'Peripheral Arteries':3}[ca]
                    thal_val = {'Normal':1, 'Fixed defect':2, 'Reversible defect':3}[thal]

                    if hvalidation(str(age), str(sex_val), str(cp_val), str(trestbps), str(chol), str(fbs_val), str(restecg_val),str(thalach),str(exang_val),str(oldpeak),str(slope_val),str(ca_val),str(thal_val)):
                        result = heart_disease([int(age),sex_val,cp_val,int(trestbps),int(chol),fbs_val,restecg_val,int(thalach),exang_val,float(oldpeak),slope_val,ca_val,thal_val])
                        input_data_dict = {
                            "age": age, "sex": sex, "cp": cp, "trestbps": trestbps, "chol": chol,
                            "fbs": fbs, "restecg": restecg, "thalach": thalach, "exang": exang,
                            "oldpeak": oldpeak, "slope": slope, "ca": ca, "thal": thal
                        }
                        process_prediction_result("Heart Disease", result, input_data_dict)
                    else:
                        for i in herror:
                            st.error(i)

    # --- Hypertension Prediction Section ---
    if (selected == "Hypertension Prediction"):
        st.title("Hypertension Disease Prediction using ML")
        with st.expander("Enter Patient Details for Hypertension Prediction"):
            col1, col2, col3 = st.columns(3)

            with col1:
                age = st.number_input('Age', min_value=1, max_value=110, value=50)
            with col2:
                sex = st.selectbox('Sex', ('Male', 'Female'))
            with col3:
                cp = st.selectbox('Chest Pain stages', ( 'Silent Heart Disease','Angina','Acute Coronary Syndrome','Chronic Heart Failure'))
            with col1:
                trestbps = st.number_input('Resting Blood Pressure in mg/dl', min_value=80, max_value=180, value=120)
            with col2:
                chol = st.number_input('Serum Cholestoral in mg/dl', min_value=160, max_value=300, value=200)
            with col3:
                fbs = st.selectbox('Fasting Blood Sugar > 120 mg/dl', ('True', 'False'))
            with col1:
                restecg = st.selectbox('Resting Electrocardiographic (ECG or EKG) results', ('Normal', 'ST-T wave abnormality', 'Probable or definite left ventricular hypertrophy'))
            with col2:
                thalach = st.number_input('Maximum Heart Rate achieved', min_value=60, max_value=220, value=150)
            with col3:
                exang = st.selectbox('Exercise Induced Angina', ('Yes', 'No'))
            with col1:
                oldpeak = st.number_input('ST depression induced by exercise', min_value=0.0, max_value=3.5, value=1.0, format="%.2f")
            with col2:
                slope = st.selectbox('Slope of the peak exercise ST segment', ('Upsloping', 'Flat', 'Downsloping'))
            with col3:
                ca = st.selectbox('Major vessels colored by flourosopy', ('Coronary Arteries', 'Aorta', 'Pulmonary Arteries', 'Peripheral Arteries'))
            with col1:
                thal = st.selectbox('Thalassemia', ('Normal', 'Fixed defect', 'Reversible defect'))

            if st.button("Hypertension's Test Result", key='hypertension_test_button'):
                with st.spinner("Loading..."):
                    sex_val = 1 if sex == 'Male' else 0
                    cp_val = {'Silent Heart Disease':0,'Angina':1,'Acute Coronary Syndrome':2,'Chronic Heart Failure':3}[cp]
                    fbs_val = 1 if fbs == 'True' else 0
                    restecg_val = {'Normal':0, 'ST-T wave abnormality':1, 'Probable or definite left ventricular hypertrophy':2}[restecg]
                    exang_val = 1 if exang == 'Yes' else 0
                    slope_val = {'Upsloping':0, 'Flat':1, 'Downsloping':2}[slope]
                    ca_val = {'Coronary Arteries':0,'Aorta':1,'Pulmonary Arteries':2,'Peripheral Arteries':3}[ca]
                    thal_val = {'Normal':1, 'Fixed defect':2, 'Reversible defect':3}[thal]
                    if hyvalidation(str(age), str(sex_val), str(cp_val), str(trestbps), str(chol), str(fbs_val), str(restecg_val),str(thalach),str(exang_val),str(oldpeak),str(slope_val),str(ca_val),str(thal_val)):
                        try:
                            result=hypertension([int(age), sex_val, cp_val, int(trestbps), int(chol), fbs_val, restecg_val, int(thalach), exang_val, float(oldpeak), slope_val, ca_val, thal_val])
                            input_data_dict = {
                                "age": age, "sex": sex, "cp": cp, "trestbps": trestbps, "chol": chol,
                                "fbs": fbs, "restecg": restecg, "thalach": thalach, "exang": exang,
                                "oldpeak": oldpeak, "slope": slope, "ca": ca, "thal": thal
                            }
                            process_prediction_result("Hypertension", result, input_data_dict)
                        except Exception as e:
                            st.error(f"An error occurred during Hypertension prediction: {e}")
                    else:
                        for i in hyerror:
                            st.error(i)

    # --- Stroke Prediction Section ---
    if (selected == 'Stroke Prediction'):
        st.title('Stroke Disease Prediction using ML')
        with st.expander("Enter Patient Details for Stroke Prediction"):
            col1, col2, col3 = st.columns(3)

            with col1:
                sex = st.selectbox('Gender', ('Male', 'Female'))
            with col2:
                age = st.number_input('Age', min_value=1, max_value=110, value=50)
            with col3:
                hypertension_input = st.selectbox('Does the Patient have HyperTension', ('Yes', 'No'))
            with col1:
                heart_disease_input = st.selectbox('Heart Disease', ('Yes', 'No'))
            with col2:
                ever_married = st.selectbox(' Ever married', ('Yes', 'No'))
            with col3:
                work_type = st.selectbox('Work Type', ('Unemployed', 'Govt Job', 'Self Employed', 'Private'))
            with col1:
                Residence_type  = st.selectbox('Residence type',('Urban' ,'Rural'))
            with col2:
                avg_glucose_level = st.number_input('Average Glucose Level in mg/dL', min_value=70.1, max_value=300.0, value=100.0, format="%.2f")
            with col3:
                bmi = st.number_input('Body Mass Index', min_value=18.5, max_value=60.0, value=25.0, format="%.2f")
            with col1:
                smoking_status = st.selectbox('Smoking Status of The Patient', ('Smokes', 'Formerly Smoked', 'Never Smoked'))

            if st.button('Stroke Test Result', key='stroke_test_button'):
                with st.spinner("Loading..."):
                    sex_val = 1 if sex == 'Male' else 0
                    hypertension_val = 1 if hypertension_input == 'Yes' else 0
                    heart_disease_val = 1 if heart_disease_input == 'Yes' else 0
                    ever_married_val = 1 if ever_married == 'Yes' else 0
                    work_type_val = {'Unemployed':1, 'Govt Job':2, 'Self Employed':3, 'Private':4}[work_type]
                    Residence_type_val = 1 if Residence_type == 'Urban' else 0
                    smoking_status_val = {'Smokes':1, 'Formerly Smoked':2, 'Never Smoked':3}[smoking_status]
                    if stvalidation(str(sex_val), str(age), str(hypertension_val), str(heart_disease_val), str(ever_married_val), str(work_type_val), str(Residence_type_val), str(avg_glucose_level), str(bmi), str(smoking_status_val)):
                        try:
                            result=stroke([sex_val, int(age), hypertension_val, heart_disease_val, ever_married_val, work_type_val, Residence_type_val, float(avg_glucose_level), float(bmi), smoking_status_val])
                            input_data_dict = {
                                "sex": sex, "age": age, "hypertension": hypertension_input, "heart_disease": heart_disease_input,
                                "ever_married": ever_married, "work_type": work_type, "Residence_type": Residence_type,
                                "avg_glucose_level": avg_glucose_level, "bmi": bmi, "smoking_status": smoking_status
                            }
                            process_prediction_result("Stroke", result, input_data_dict)
                        except Exception as e:
                            st.error(f"An error occurred during Stroke prediction: {e}")
                    else:
                        for i in serror:
                            st.error(i)

    # --- Lung Cancer Prediction Section ---
    if (selected == "Lung Cancer Prediction"):
        st.title("Lung Cancer Disease Prediction using ML")
        with st.expander("Enter Patient Details for Lung Cancer Prediction"):
            col1, col2, col3, col4 = st.columns(4)

            with col1:
                GENDER = st.selectbox('Gender of the Patient', ('Male', 'Female'))
            with col2:
                AGE = st.number_input('Age of the Patient', min_value=1, max_value=110, value=50)
            with col3:
                SMOKING = st.selectbox('SMOKING', ('Yes', 'No'))
            with col4:
                YELLOW_FINGERS = st.selectbox('Does the Patients Fingers are Yellow ', ('Yes', 'No'))
            with col1:
                ANXIETY = st.selectbox('ANXIETY', ('Yes', 'No'))
            with col2:
                PEER_PRESSURE = st.selectbox('PEER PRESSURE', ('Yes', 'No'))
            with col3:
                CHRONIC_DISEASE = st.selectbox('CHRONIC DISEASE', ('Yes', 'No'))
            with col4:
                FATIGUE  = st.selectbox('FATIGUE ', ('Yes', 'No'))
            with col1:
                ALLERGY  = st.selectbox('ALLERGY ', ('Yes', 'No'))
            with col2:
                WHEEZING = st.selectbox('WHEEZING', ('Yes', 'No'))
            with col3:
                ALCOHOL_CONSUMING = st.selectbox('ALCOHOL CONSUPTION', ('Yes', 'No'))
            with col4:
                COUGHING = st.selectbox('COUGHING', ('Yes', 'No'))
            with col1:
                SHORTNESS_OF_BREATH = st.selectbox('SHORTNESS of BREATH', ('Yes', 'No'))
            with col2:
                SWALLOWING_DIFFICULTY = st.selectbox('SWALLOWING DIFFCULTY', ('Yes', 'No'))
            with col3:
                CHEST_PAIN = st.selectbox('CHEST PAIN', ('Yes', 'No'))

            if st.button("Lung Cancer Test Result", key='lung_cancer_test_button'):
                with st.spinner("Loading..."):
                    GENDER_val = 1 if GENDER == 'Male' else 0
                    SMOKING_val = 1 if SMOKING == 'Yes' else 0
                    YELLOW_FINGERS_val = 1 if YELLOW_FINGERS == 'Yes' else 0
                    ANXIETY_val = 1 if ANXIETY == 'Yes' else 0
                    PEER_PRESSURE_val = 1 if PEER_PRESSURE == 'Yes' else 0
                    CHRONIC_DISEASE_val = 1 if CHRONIC_DISEASE == 'Yes' else 0
                    FATIGUE_val = 1 if FATIGUE == 'Yes' else 0
                    ALLERGY_val = 1 if ALLERGY == 'Yes' else 0
                    WHEEZING_val = 1 if WHEEZING == 'Yes' else 0
                    ALCOHOL_CONSUMING_val = 1 if ALCOHOL_CONSUMING == 'Yes' else 0
                    COUGHING_val = 1 if COUGHING == 'Yes' else 0
                    SHORTNESS_OF_BREATH_val = 1 if SHORTNESS_OF_BREATH == 'Yes' else 0
                    SWALLOWING_DIFFICULTY_val = 1 if SWALLOWING_DIFFICULTY == 'Yes' else 0
                    CHEST_PAIN_val = 1 if CHEST_PAIN == 'Yes' else 0

                    if luvalidation(str(GENDER_val), str(AGE), str(SMOKING_val), str(YELLOW_FINGERS_val), str(ANXIETY_val), str(PEER_PRESSURE_val), str(CHRONIC_DISEASE_val), str(FATIGUE_val), str(ALLERGY_val), str(WHEEZING_val), str(ALCOHOL_CONSUMING_val), str(COUGHING_val), str(SHORTNESS_OF_BREATH_val), str(SWALLOWING_DIFFICULTY_val), str(CHEST_PAIN_val)):
                        try:
                            result=lung([GENDER_val, AGE, SMOKING_val, YELLOW_FINGERS_val, ANXIETY_val, PEER_PRESSURE_val, CHRONIC_DISEASE_val, FATIGUE_val, ALLERGY_val, WHEEZING_val, ALCOHOL_CONSUMING_val, COUGHING_val, SHORTNESS_OF_BREATH_val, SWALLOWING_DIFFICULTY_val, CHEST_PAIN_val])
                            input_data_dict = {
                                "GENDER": GENDER, "AGE": AGE, "SMOKING": SMOKING, "YELLOW_FINGERS": YELLOW_FINGERS,
                                "ANXIETY": ANXIETY, "PEER_PRESSURE": PEER_PRESSURE, "CHRONIC_DISEASE": CHRONIC_DISEASE,
                                "FATIGUE": FATIGUE, "ALLERGY": ALLERGY, "WHEEZING": WHEEZING,
                                "ALCOHOL_CONSUMING": ALCOHOL_CONSUMING, "COUGHING": COUGHING,
                                "SHORTNESS_OF_BREATH": SHORTNESS_OF_BREATH, "SWALLOWING_DIFFICULTY": SWALLOWING_DIFFICULTY,
                                "CHEST_PAIN": CHEST_PAIN
                            }
                            process_prediction_result("Lung Cancer", result, input_data_dict)
                        except Exception as e:
                            st.error(f"An error occurred during Lung Cancer prediction: {e}")
                    else:
                        for i in luerror:
                            st.error(i)

def authenticate_admin(username, password):
    print(f"Attempting to authenticate admin: {username}...")
    success, data_or_message = db_utils.get_admin(username)

    if not success: # Admin not found or DB error
        print(f"Admin authentication failed for {username}: {data_or_message}")
        return None

    admin_data = data_or_message # If success, data_or_message is admin_data
    try:
        if pwd_context.verify(password, admin_data["password"]):
            print(f"Password verified for admin {username}.")
            return admin_data
        print(f"Password verification failed for admin {username}.")
        return None
    except Exception as e: # Catch a broader exception for now to see the type
        print(f"Error during password verification for admin {username}: {e}")
        # Specifically catch passlib.exc.UnknownHashError
        if "UnknownHashError" in str(e):
            print(f"Hash format for admin {username} is invalid. Please re-register this admin account.")
            return None
        return None

def create_admin(username, name, email, password):
    print(f"Attempting to create admin: {username}, {name}, {email}...")
    hashed = pwd_context.hash(password)
    success, message = db_utils.add_admin(username, name, email, hashed)
    if success:
        print(f"Admin {username} created and saved to DB.")
        return True, None
    else:
        print(f"Admin registration failed for {username}: {message}")
        return False, message

def admin_login_register_section(parent_container):
    with parent_container:
        st.markdown('<div class="login-container">', unsafe_allow_html=True)
        st.title("Admin Panel — Login / Register")

        tab1, tab2 = st.tabs(["🔐 Admin Login ", "📝 Admin Register"])

        # ADMIN LOGIN TAB
        with tab1:
            st.subheader("Admin Login")
            admin_username = st.text_input("Admin Username", key="admin_login_username")
            admin_password = st.text_input("Admin Password", type="password", key="admin_login_password")

            if st.button("Login as Admin", key="admin_login_button"):
                st.info("Attempting admin login...")
                admin_user = authenticate_admin(admin_username, admin_password)
                if admin_user:
                    st.session_state.admin_logged_in = True
                    st.session_state.is_admin = True
                    st.session_state.admin_username = admin_user["username"]
                    st.session_state.admin_name = admin_user["name"]
                    st.session_state.admin_email = admin_user["email"]
                    st.session_state.admin_id = admin_user["id"]
                    st.session_state.admin_just_logged_in = True
                    st.session_state.current_page = "admin_dashboard" # Redirect to admin dashboard
                    st.rerun()
                    
                else:
                    st.error("Invalid admin username or password")
        # ADMIN REGISTER TAB
        with tab2:
            st.subheader("Register New Admin")
            r_admin_username = st.text_input("Choose Admin Username", key="reg_admin_user")
            r_admin_name = st.text_input("Admin Full Name", key="reg_admin_name")
            r_admin_email = st.text_input("Admin Email", key="reg_admin_email")
            r_admin_pass = st.text_input("Admin Password", type="password", key="reg_admin_pass")
            r_admin_pass2 = st.text_input("Confirm Admin Password", type="password", key="reg_admin_pass_confirm")

            if st.button("Register Admin", key="admin_register_button"):
                if not r_admin_username or not r_admin_name or not r_admin_email or not r_admin_pass or not r_admin_pass2:
                    st.error("All fields are required.")
                elif r_admin_pass != r_admin_pass2:
                    st.error("Passwords do not match")
                elif len(r_admin_pass) < 6:
                    st.error("Password must be at least 6 characters")
                else:
                    created, message = create_admin(r_admin_username, r_admin_name, r_admin_email, r_admin_pass)
                    if created:
                        st.success("Admin account created! You can now login.")
                    else:
                        st.error(f"Admin registration failed: {message}")
        st.markdown('</div>', unsafe_allow_html=True)

def user_login_register_section(parent_container):
    with parent_container:
        st.markdown('<div class="login-container">', unsafe_allow_html=True)
        st.title("Health Prediction System — Login / Register")

        tab1, tab2 = st.tabs(["🔐 Login ", "📝 Register"])

        # -------------------------
        # LOGIN TAB
        # -------------------------
        with tab1:
            st.subheader("Login to Continue")

            username = st.text_input("Username", key="login_username")
            password = st.text_input("Password", type="password", key="login_password")

            if st.button("Login", key="login_button"):
                st.info("Attempting login...")
                user = authenticate(username, password)
                if user:
                    st.session_state.logged_in = True
                    st.session_state.username = user["username"]
                    st.session_state.name = user["name"]
                    st.session_state.email = user["email"]
                    st.session_state.user_id = user["id"] # Store user ID
                    st.session_state.just_logged_in = True
                    st.session_state.current_page = "prediction" # Redirect to prediction page on successful login
                    st.rerun()
                    print("Login successful, session state updated. Switching page.")

                else:
                    st.error("Invalid username or password")
                    print("Login failed: Invalid username or password.")

        # -------------------------
        # REGISTER TAB
        # -------------------------
        with tab2:
            st.subheader("Create a New Account")

            r_username = st.text_input("Choose a Username", key="reg_user")
            r_name = st.text_input("Full Name", key="reg_name")
            r_email = st.text_input("Email", key="reg_email") # New email field
            r_pass = st.text_input("Password", type="password", key="reg_pass")
            r_pass2 = st.text_input("Confirm Password", type="password", key="reg_pass_confirm")

            if st.button("Register", key="register_button"):
                st.info("Attempting registration...")
                if not r_username or not r_name or not r_email or not r_pass or not r_pass2:
                    st.error("All fields are required.")
                    print("Registration failed: All fields are required.")
                elif r_pass != r_pass2:
                    st.error("Passwords do not match")
                    print("Registration failed: Passwords do not match.")
                elif len(r_pass) < 6:
                    st.error("Password must be at least 6 characters")
                    print("Registration failed: Password too short.")
                else:
                    created, message = create_user(r_username, r_name, r_email, r_pass) # Get message
                    if created:
                        st.success("Account created! You can now login.")
                        print(f"Registration successful for {r_username}.")
                    else:
                        st.error(f"Registration failed: {message}") # Display detailed message
                        print(f"Registration failed for {r_username}: {message}.")
        st.markdown('</div>', unsafe_allow_html=True) # Close the login-container div


def admin_dashboard():
    if st.session_state.get("admin_just_logged_in"):
        st.success(f"Welcome back, {st.session_state.admin_name}!")
        st.session_state.admin_just_logged_in = False
    st.title(f"Admin Dashboard - Welcome, {st.session_state.admin_name}")

    col1, col2, col3 = st.columns([1, 4, 1])
    with col1:
        if st.button("Logout Admin", key="admin_logout_btn"):
            st.session_state.admin_logged_in = False
            st.session_state.is_admin = False
            st.session_state.admin_username = ""
            st.session_state.admin_name = ""
            st.session_state.admin_email = ""
            if 'admin_id' in st.session_state:
                del st.session_state.admin_id
            st.session_state.current_page = "login"
            st.rerun()

    st.subheader("Search Users")
    search_username = st.text_input("Enter Username to Search", key="admin_search_username")
    
    if st.button("Search User", key="admin_search_user_btn"):
        if search_username:
            success, user_data = db_utils.get_user(search_username)
            if success:
                st.session_state.searched_user = user_data
                st.session_state.view_user_history = False # Reset history view
            else:
                st.session_state.searched_user = None
                st.error(f"User '{search_username}' not found.")
        else:
            st.error("Please enter a username to search.")

    if 'searched_user' in st.session_state and st.session_state.searched_user:
        user = st.session_state.searched_user
        st.subheader(f"User Information for: {user['username']}")
        st.write(f"**ID:** {user['id']}")
        st.write(f"**Name:** {user['name']}")
        st.write(f"**Email:** {user['email']}")
        
        if st.button(f"View Prediction History for {user['username']}", key=f"view_history_{user['id']}"):
            st.session_state.view_user_history = True
            st.session_state.user_history_id = user['id']
            st.session_state.user_history_name = user['username']

        if st.session_state.view_user_history and st.session_state.user_history_id == user['id']:
            st.subheader(f"Prediction History for {st.session_state.user_history_name}")
            success, history_data = db_utils.get_user_history(st.session_state.user_history_id)
            if success and history_data:
                df_user_history = pd.DataFrame(history_data)
                df_user_history['timestamp'] = pd.to_datetime(df_user_history['timestamp']).dt.strftime('%Y-%m-%d %H:%M:%S')
                st.dataframe(df_user_history, use_container_width=True)
            else:
                st.info(f"No prediction history available for {st.session_state.user_history_name}.")

    st.markdown("---") # Separator

    st.subheader("All User Prediction History")
    success, all_history_data = db_utils.get_all_prediction_history()

    if success and all_history_data:
        df_history = pd.DataFrame(all_history_data)
        df_history['timestamp'] = pd.to_datetime(df_history['timestamp']).dt.strftime('%Y-%m-%d %H:%M:%S')
        st.dataframe(df_history, use_container_width=True)
    else:
        st.info("No prediction history available yet.")

    st.subheader("All Registered Users")
    success, all_users_data = db_utils.get_all_users()
    if success and all_users_data:
        df_users = pd.DataFrame(all_users_data)
        st.dataframe(df_users, use_container_width=True)
    else:
        st.info("No users registered yet.")

# -------------------------
# MAIN APP LOGIC
# -------------------------
if st.session_state.current_page == "prediction":
    prediction_page()
elif st.session_state.current_page == "history":
    history_page()
elif st.session_state.current_page == "admin_dashboard":
    admin_dashboard()
else:  # Default to login page
    col_left, col_center, col_right = st.columns([1, 2, 1])
    with col_center:
        st.markdown('<div class="login-container">', unsafe_allow_html=True)
        st.title("Welcome to Health Prediction System")
        st.write("Please select your role to proceed:")

        role_choice = st.radio(
            "Select Role:",
            ('User', 'Admin'),
            key="role_selection",
            horizontal=True
        )

        if role_choice == 'User':
            user_login_register_section(col_center)
        elif role_choice == 'Admin':
            admin_login_register_section(col_center)
        st.markdown('</div>', unsafe_allow_html=True)

# Ensure database tables exist on app startup
db_utils.create_all_tables()