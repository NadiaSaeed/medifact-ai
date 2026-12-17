

import streamlit as st
import sqlite3
from datetime import datetime
from pathlib import Path

# ---------------- CONFIGURATION ----------------

st.set_page_config(
    page_title="MediFact AI",
    page_icon="🏥",
    layout="wide"
)

DB_PATH = Path(__file__).parent / "medifact.db"

# ---------------- DATABASE ----------------

def init_database():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            gender TEXT,
            blood_group TEXT,
            phone TEXT,
            created_at TEXT
        )
    """)
    conn.commit()
    conn.close()


def save_patient(name, age, gender, blood_group, phone):
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        INSERT INTO patients
        (name, age, gender, blood_group, phone, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        name, age, gender, blood_group, phone,
        datetime.now().isoformat()
    ))
    conn.commit()
    conn.close()


def get_patients():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    patients = conn.execute(
        "SELECT * FROM patients ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return patients


init_database()

# ---------------- DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background-color: #F5F8FA;
}
[data-testid="stSidebar"] {
    background-color: #102A43;
}
[data-testid="stSidebar"] * {
    color: white !important;
}
.main-title {
    color: #123B55;
    font-size: 34px;
    font-weight: 800;
}
.subtitle {
    color: #607D8B;
    font-size: 15px;
}
.metric-card {
    background: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #E1EAF0;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

st.sidebar.title("🏥 MediFact AI")
st.sidebar.caption("Your Personal Health Companion")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Patient Profile",
        "Prescriptions",
        "Medications",
        "Laboratory Reports",
        "Medical History",
        "AI Health Assistant",
        "Doctor Summary"
    ]
)

st.sidebar.divider()
st.sidebar.caption("MediFact AI | Prototype")

# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    patients = get_patients()

    st.markdown(
        '<div class="main-title">Healthcare Dashboard</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="subtitle">Your medical history, medication and health journey.</div>',
        unsafe_allow_html=True
    )

    st.write("")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Registered Patients", len(patients))

    with c2:
        st.metric("Prescriptions", "0")

    with c3:
        st.metric("Active Medications", "0")

    st.divider()

    st.subheader("Welcome to MediFact AI")

    st.info(
        "Manage your personal healthcare information "
        "from one organized platform."
    )

    st.subheader("Recent Patient Profiles")

    if patients:
        for patient in patients[:5]:
            st.markdown(
                f"**{patient['name']}** · "
                f"Age: {patient['age']} · "
                f"Blood group: {patient['blood_group'] or 'Not provided'}"
            )
    else:
        st.write("No patient profiles registered yet.")

    st.caption(
        "Demonstration application. Use synthetic patient data only."
    )

# ---------------- PATIENT PROFILE ----------------

elif page == "Patient Profile":

    st.title("👤 Patient Profile")
    st.write("Register and manage patient information.")

    with st.form("patient_form"):

        name = st.text_input("Full Name")
        age = st.number_input("Age", min_value=0, max_value=120, value=25)

        gender = st.selectbox(
            "Gender",
            ["Not specified", "Male", "Female", "Other"]
        )

        blood_group = st.selectbox(
            "Blood Group",
            [
                "Not specified", "A+", "A-", "B+", "B-",
                "AB+", "AB-", "O+", "O-"
            ]
        )

        phone = st.text_input("Phone Number")

        submitted = st.form_submit_button(
            "Save Patient Profile",
            use_container_width=True
        )

        if submitted:
            if not name.strip():
                st.error("Please enter the patient's name.")
            elif age == 0:
                st.error("Please enter a valid age.")
            else:
                save_patient(
                    name.strip(),
                    int(age),
                    gender,
                    blood_group,
                    phone.strip()
                )
                st.success("Patient profile saved successfully!")
                st.rerun()

    st.divider()
    st.subheader("Registered Patients")

    patients = get_patients()

    if patients:
        for patient in patients:
            with st.expander(patient["name"]):
                st.write(f"Age: {patient['age']}")
                st.write(f"Gender: {patient['gender']}")
                st.write(f"Blood Group: {patient['blood_group']}")
                st.write(f"Phone: {patient['phone']}")
    else:
        st.info("No patient profiles available.")

# ---------------- FUTURE MODULES ----------------

else:

    st.title(page)

    st.info(
        f"The {page} module is planned for the next development phase."
    )

    st.write(
        "This section will be implemented and tested "
        "incrementally."
    )

    st.caption(
        "No diagnosis or medication recommendations are provided."
    )
