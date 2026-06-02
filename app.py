import streamlit as st
import pandas as pd
from datetime import date
from database import create_table, add_patient, get_all_patients, get_patient_by_id, update_patient, delete_patient
from model import predict_health
from theme import apply_theme, page_header

# PAGE CONFIG 
st.set_page_config(
    page_title="MIRA Health Prediction",
    page_icon="assets/favicon.ico",
    layout="wide"
)

# APPLY THEME 
#Injects custom CSS for professional look and feel
apply_theme()

# INITIALIZE DATABASE
# Runs every time the app loads
# create_table() only creates the table if it doesn't exist yet (IF NOT EXISTS)
create_table()

# SIDEBAR NAVIGATION 
st.sidebar.title("MIRA")
st.sidebar.markdown("**Medical Intelligence Robotic Automation**")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    ["Home", "Add Patient", "View Records", "Edit Record", "Delete Record"]
)


# PAGE 1 — HOME

if page == "Home":
    page_header("MIRA — Medical Intelligence Robotic Automation", "AI-Powered Health Prediction System")

    # Summary metrics row
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Patients", len(get_all_patients()))

    with col2:
        st.metric("ML Model", "Random Forest")

    with col3:
        st.metric("Prediction Type", "CVD + Blood Risk")

    st.markdown("---")

    # How it works section
    st.markdown("""
    **How it works**

    1. Add a patient with their blood test results
    2. MIRA automatically predicts health risks using a trained ML model
    3. View, edit, or delete patient records at any time

    **Fields assessed**

    - Glucose — Diabetes risk screening
    - Cholesterol — Cardiovascular risk screening
    - Haemoglobin — Anaemia risk screening (WHO thresholds)

    *Note: MIRA is a screening tool only. Results should always be reviewed by a qualified physician.*
    """)



# PAGE 2 — ADD PATIENT

elif page == "Add Patient":
    page_header("Add New Patient", "Enter patient details and blood test results for AI health screening")

    with st.form("add_patient_form"):
        st.subheader("Patient Information")

        col1, col2 = st.columns(2)

        with col1:
            full_name = st.text_input("Full Name *")
            email     = st.text_input("Email Address *")
            glucose   = st.number_input(
                "Glucose (mg/dL) *",
                min_value=0.0,
                max_value=600.0,
                value=90.0,
                step=0.1,
                help="Normal fasting glucose: 70–99 mg/dL"
            )
            haemoglobin = st.number_input(
                "Haemoglobin (g/dL) *",
                min_value=0.0,
                max_value=25.0,
                value=13.5,
                step=0.1,
                help="Normal range: 12–17.5 g/dL"
            )

        with col2:
            dob = st.date_input(
                "Date of Birth *",
                min_value=date(1900, 1, 1),
                max_value=date.today(),
                value=date(1990, 1, 1)
            )
            cholesterol = st.number_input(
                "Cholesterol (mg/dL) *",
                min_value=0.0,
                max_value=800.0,
                value=180.0,
                step=0.1,
                help="Normal: below 200 mg/dL"
            )

        st.markdown("---")
        submitted = st.form_submit_button("Predict and Save Patient")

    #  FORM SUBMISSION 
    if submitted:
        from validate import validate_all

        # Run all validations
        errors = validate_all(full_name, dob, email, glucose, haemoglobin, cholesterol)

        if errors:
            # Show all validation errors
            for error in errors:
                st.error(error)
        else:
            # All inputs valid — generate prediction and save
            with st.spinner("Generating health prediction..."):
                try:
                    remarks = predict_health(glucose, haemoglobin, cholesterol, dob)

                    # Save to database
                    add_patient(
                        full_name   = full_name.strip(),
                        dob         = str(dob),
                        email       = email.strip().lower(),
                        glucose     = glucose,
                        haemoglobin = haemoglobin,
                        cholesterol = cholesterol,
                        remarks     = remarks
                    )

                    st.success("Patient record saved successfully.")
                    st.markdown("### AI Health Prediction")
                    st.info(remarks)

                except Exception as e:
                    # Handle duplicate email (UNIQUE constraint violation)
                    if "UNIQUE constraint failed" in str(e):
                        st.error("A patient with this email already exists.")
                    else:
                        st.error(f"An error occurred: {e}")



# PAGE 3 — VIEW RECORDS

elif page == "View Records":
    page_header("Patient Records", "Browse and review all patient health records")

    records = get_all_patients()

    if not records:
        st.info("No patient records found. Add a patient to get started.")
    else:
        st.success(f"Total records: {len(records)}")

        # Convert to DataFrame for clean tabular display
        df = pd.DataFrame(records, columns=[
            "ID", "Full Name", "DOB", "Email",
            "Glucose", "Haemoglobin", "Cholesterol", "Remarks"
        ])
        # Add serial number column for display
        df.insert(0, "Sl No", range(1, len(df) + 1))

        # Display full table including AI Remarks column
        st.subheader("Patient List")
        st.dataframe(
            df[["Sl No","ID", "Full Name", "DOB", "Email", "Glucose", "Haemoglobin", "Cholesterol", "Remarks"]],
            use_container_width=True,
            hide_index=True,  # hides the default pandas 0,1,2 index column
            column_config={
                "Remarks": st.column_config.TextColumn(
                    "Remarks (AI Prediction)",
                    width="large"  # gives Remarks column more display space
                )
            }
        )

        # Show full prediction details for a selected patient
        st.markdown("---")
        st.subheader("View Full Health Prediction")

        patient_names = [f"{r[0]} — {r[1]}" for r in records]

        selected    = st.selectbox("Select a patient to view prediction details:", patient_names)
        selected_id = int(selected.split(" — ")[0])

        patient = get_patient_by_id(selected_id)
        if patient:
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"**Name:** {patient[1]}")
                st.markdown(f"**Date of Birth:** {patient[2]}")
                st.markdown(f"**Email:** {patient[3]}")
            with col2:
                st.markdown(f"**Glucose:** {patient[4]} mg/dL")
                st.markdown(f"**Haemoglobin:** {patient[5]} g/dL")
                st.markdown(f"**Cholesterol:** {patient[6]} mg/dL")

            st.markdown("### AI Health Prediction Remarks")
            st.info(patient[7])



# PAGE 4 — EDIT RECORD

elif page == "Edit Record":
    page_header("Edit Patient Record", "Update patient information and regenerate health prediction")

    records = get_all_patients()

    if not records:
        st.info("No patient records found. Add a patient to get started.")
    else:
        # Step 1 — Select patient to edit
        patient_names = [f"{r[0]} — {r[1]}" for r in records]
        selected      = st.selectbox("Select patient to edit:", patient_names)
        selected_id   = int(selected.split(" — ")[0])

        patient = get_patient_by_id(selected_id)

        if patient:
            st.markdown("---")
            st.subheader(f"Editing: {patient[1]}")

            # Pre-fill the form with the patient's existing values
            with st.form("edit_patient_form"):
                col1, col2 = st.columns(2)

                with col1:
                    full_name = st.text_input("Full Name *", value=patient[1])
                    email     = st.text_input("Email Address *", value=patient[3])
                    glucose   = st.number_input(
                        "Glucose (mg/dL) *",
                        min_value=0.0, max_value=600.0,
                        value=float(patient[4]), step=0.1
                    )
                    haemoglobin = st.number_input(
                        "Haemoglobin (g/dL) *",
                        min_value=0.0, max_value=25.0,
                        value=float(patient[5]), step=0.1
                    )

                with col2:
                    dob = st.date_input(
                        "Date of Birth *",
                        value=date.fromisoformat(patient[2]),
                        min_value=date(1900, 1, 1),
                        max_value=date.today()
                    )
                    cholesterol = st.number_input(
                        "Cholesterol (mg/dL) *",
                        min_value=0.0, max_value=800.0,
                        value=float(patient[6]), step=0.1
                    )

                st.markdown("---")
                submitted = st.form_submit_button("Update and Re-Predict")

            # EDIT FORM SUBMISSION
            if submitted:
                from validate import validate_all

                # Validate all updated inputs
                errors = validate_all(full_name, dob, email, glucose, haemoglobin, cholesterol)

                if errors:
                    for error in errors:
                        st.error(error)
                else:
                    with st.spinner("Re-generating health prediction..."):
                        try:
                            # Generate new prediction with updated values
                            remarks = predict_health(glucose, haemoglobin, cholesterol, dob)

                            # Save updated record to database
                            update_patient(
                                patient_id  = selected_id,
                                full_name   = full_name.strip(),
                                dob         = str(dob),
                                email       = email.strip().lower(),
                                glucose     = glucose,
                                haemoglobin = haemoglobin,
                                cholesterol = cholesterol,
                                remarks     = remarks
                            )

                            st.success("Patient record updated successfully.")
                            st.markdown("### Updated AI Health Prediction")
                            st.info(remarks)

                        except Exception as e:
                            if "UNIQUE constraint failed" in str(e):
                                st.error("A patient with this email already exists.")
                            else:
                                st.error(f"An error occurred: {e}")



# PAGE 5 — DELETE RECORD

elif page == "Delete Record":
    page_header("Delete Patient Record", "Permanently remove a patient record from the system")

    records = get_all_patients()

    if not records:
        st.info("No patient records found. Add a patient to get started.")
    else:
        # Step 1 — Select patient to delete
        patient_names = [f"{r[0]} — {r[1]}" for r in records]
        selected      = st.selectbox("Select patient to delete:", patient_names)
        selected_id   = int(selected.split(" — ")[0])

        patient = get_patient_by_id(selected_id)

        if patient:
            st.markdown("---")

            # Show patient details before confirming deletion
            st.subheader("Patient Details")
            col1, col2 = st.columns(2)

            with col1:
                st.markdown(f"**Name:** {patient[1]}")
                st.markdown(f"**Date of Birth:** {patient[2]}")
                st.markdown(f"**Email:** {patient[3]}")
            with col2:
                st.markdown(f"**Glucose:** {patient[4]} mg/dL")
                st.markdown(f"**Haemoglobin:** {patient[5]} g/dL")
                st.markdown(f"**Cholesterol:** {patient[6]} mg/dL")

            st.markdown("---")

            # Confirmation checkbox prevents accidental deletion
            confirm = st.checkbox(f"I confirm I want to permanently delete {patient[1]}'s record")

            if confirm:
                if st.button("Delete Patient", type="primary"):
                    delete_patient(selected_id)
                    st.success(f"{patient[1]}'s record has been deleted successfully.")
                    st.rerun()  # refresh the page to update the patient list