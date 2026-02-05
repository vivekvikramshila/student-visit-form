import streamlit as st
import requests
from datetime import date

# ================= API =================
API_URL = "https://script.google.com/macros/s/AKfycby0qZd8JA4DpK0bqY19_1PFugW-JQUOpKCP257aeEc5mmj2H_dnevl57HjwZ4FsR1ebew/exec"

# ================= MASTER DATA =================
DISTRICT_SCHOOL = {
    "Bahraich": [
        "GIC Bahraich","GGIC Bahraich","GIC Rampurwa","GIC Lakhaikala",
        "GGIC Mamraj Nurpur Payagpur","GGIC Nawabganj Nanpara",
        "GGIC Basahaipate","GGIC Kaiserganj"
    ],
    "Balarampur": ["GIC Darichaura"],
    "Barabanki": [
        "GIC Barauli Jata","GIC Suratganj, GGIC Barabanki",
        "G.H.S. Mittayi","GGIC Barabanki"
    ],
    "Gonda": ["FAAGIC Gonda","GGIC Gonda"],
    "Lucknow": [
        "GGIC Gomti Nagar","GGIC Hussianabad",
        "GGIC Chhoti Jublie","GGIC Nishatganj"
    ],
    "Shravasti": [
        "GGIC Mahamaya, Neelam GGIC Gilula",
        "Neelam GGIC Gilula, GGIC Bhinga",
        "GGIC Mahamaya",
        "GGIC Bhinga, GIC Gabbapur"
    ],
    "Sitapur": [
        "Pt. Ddu Akbarpur, Pahla Block",
        "GIC Butasganj",
        "PM Shree Pt. D.D.U. Jajaur",
        "GGIC Imaliya Sultanpur",
        "PM Shree Pt. D.D.U. Akbapur"
    ]
}

FIELD_TEAM = [
    "Amit Pandey","Divya Bhaarti","Saurav Shukla",
    "Soma Choushury","Yogendra Shukla","Vivek Mishra"
]

# ================= SESSION =================
if "batch" not in st.session_state:
    st.session_state.batch = []

# ================= UI =================
st.set_page_config(page_title="Career Guidance Visit Monitoring Form", layout="wide")

st.markdown("""
<style>

/* Page background */
.stApp {
    background-color: #ADD8E6;
}

/* Main heading */
.title {
    text-align: center;
    font-size: 38px;
    font-weight: 700;
    color: #1f3c88;
    margin-bottom: 25px;
}

/* Form Card */
.section {
    background: #ffffff;
    padding: 18px;
    border-radius: 8px;
    border: 2px solid #dcdcdc;
    margin-bottom: 20px;
}

/* All headings center */
h1, h2, h3, h4 {
    text-align: center !important;
    color: #1f3c88;
}

/* Labels in color */
label {
    color: #1f3c88 !important;
    font-weight: 600;
    text-align: center;
    width: 100%;
}

/* Text, Number, Date Inputs – same style as dropdown */
.stTextInput input,
.stNumberInput input,
.stDateInput input,
.stTextArea textarea {
    background-color: #eef5ff !important;   /* same as dropdown */
    color: #000000 !important;
    border: 1px solid #1f77b4 !important;
    border-radius: 6px;
    text-align: center;
}

/* Dropdown (Selectbox) */
.stSelectbox div[data-baseweb="select"] > div {
    background-color: #eef5ff !important;
    color: #000000 !important;
    border: 1px solid #1f77b4 !important;
    border-radius: 6px;
    text-align: center;
}

/* Dropdown options */
ul[role="listbox"] {
    background-color: #ffffff !important;
    border: 1px solid #1f77b4 !important;
}

ul[role="listbox"] li {
    color: #000000 !important;
}

ul[role="listbox"] li:hover {
    background-color: #dbe9ff !important;
}

ul[role="listbox"] li[aria-selected="true"] {
    background-color: #1f77b4 !important;
    color: #ffffff !important;
}

/* Dropdown arrow */
.stSelectbox svg {
    fill: #1f77b4 !important;
}

/* Columns content center */
[data-testid="column"] {
    text-align: center;
}

/* Buttons */
.stButton>button {
    background-color: #1f77b4;
    color: white !important;
    font-weight: 600;
    border-radius: 6px;
    border: none;
    padding: 6px 18px;
}
.stButton>button:hover {
    background-color: #145a86;
}

</style>
""", unsafe_allow_html=True)

st.markdown("<div class='title'>Career Guidance Visit Monitoring Form</div>", unsafe_allow_html=True)

# ================= BASIC INFO =================
st.markdown("<div class='section'>", unsafe_allow_html=True)
c1,c2,c3 = st.columns(3)
with c1:
    visit_date = st.date_input("Date", value=date.today())
with c2:
    district = st.selectbox("District", list(DISTRICT_SCHOOL.keys()))
with c3:
    school = st.selectbox("School", DISTRICT_SCHOOL[district])
st.markdown("</div>", unsafe_allow_html=True)

# ================= STUDENT & CII =================
st.markdown("<div class='section'>", unsafe_allow_html=True)
st.subheader("Student and CII Progress Details")

r1c1,r1c2,r1c3 = st.columns(3)
with r1c1:
    Classes = st.selectbox("Classes", ["Class-9","Class-10","Class-11","Class-12"])
with r1c2:
    Total_students = st.number_input("Total number of students present", min_value=0)
with r1c3:
    Students_reached = st.number_input("Students reached / registered", min_value=0)

Student_Coverage = round((Students_reached*100)/Total_students,2) if Total_students>0 else 0

r2c1,r2c2,r2c3 = st.columns(3)
with r2c1:
    st.text_input("Student Coverage %", value=Student_Coverage, disabled=True)
with r2c2:
    Are_CII = st.selectbox("Are psychometric (CII) being done in school?", ["Yes","No"])

if Are_CII == "Yes":
    with r2c3:
        CII_completed = st.number_input("Number of students who have completed CII", min_value=0)
    CII_Percentage = round((CII_completed*100)/Students_reached,2) if Students_reached>0 else 0

    r3c1,_,_ = st.columns(3)
    with r3c1:
        st.text_input("CII Completion Percentage (%)", value=CII_Percentage, disabled=True)
else:
    CII_completed = 0
    CII_Percentage = 0

st.markdown("</div>", unsafe_allow_html=True)

# ================= CAREER & BASELINE =================
st.markdown("<div class='section'>", unsafe_allow_html=True)
st.subheader("Career and Baseline Progress Details")

r4c1,r4c2,r4c3 = st.columns(3)
with r4c1:
    Career_Hub_Ready = st.selectbox("Career Hub Ready", ["Yes","No"])
with r4c2:
    Career_Hub_has = st.selectbox(
        "Career Hub has..",
        ["Posters","Pankh Diaries","Updated activity register","Career Cards"]
    )
with r4c3:
    Career_Club = st.selectbox("Career Club is active?", ["Yes","No"])

r5c1,r5c2,r5c3 = st.columns(3)
with r5c1:
    Baseline_completed = st.selectbox("Baseline has been completed", ["Yes","No"])
with r5c2:
    if Baseline_completed == "Yes":
        Baseline_total = st.number_input("Give total number of Baseline conducted", min_value=0)
    else:
        Baseline_total = 0
with r5c3:
    PTM = st.selectbox("Parent Teachers Meeting are being organised in school?", ["Yes","No"])

r6c1,r6c2,r6c3 = st.columns(3)
with r6c1:
    Timetable = st.selectbox("Is Career Guidance session part of the timetable?", ["Yes","No"])
with r6c2:
    Teacher_register = st.selectbox("Does the Teacher Register have details of CII results?", ["Yes","No"])
with r6c3:
    Pankh_update = st.selectbox("Students have updated their career plan in the Pankh diaries?", ["Yes","No"])

r7c1,r7c2,r7c3 = st.columns(3)
with r7c1:
    Pankh_Diary = st.selectbox("Pankh Diary Updated", ["Yes","No"])
with r7c2:
    Group_counselling = st.selectbox(
        "Group Counselling planned?",
        ["Planned","Ongoing","Some","Not yet"]
    )
with r7c3:
    Counselling_done = st.selectbox("Counselling being done in school?", ["Yes","No"])

r8c1,r8c2,r8c3 = st.columns(3)
with r8c1:
    Discussion = st.text_area("Give details discussions with nodal teachers during visit")
with r8c2:
    Field_member = st.selectbox("Name of field team member", FIELD_TEAM)

st.markdown("</div>", unsafe_allow_html=True)

# ================= ADD TO BATCH =================
if st.button("➕ Add Entry to Batch"):
    record = {
        "Date": str(visit_date),
        "District": district,
        "School": school,
        "Classes": Classes,
        "Total number of students present": Total_students,
        "Students reached / registered": Students_reached,
        "Student Coverage %": Student_Coverage,
        "Are psychometric (CII) being done in school?": Are_CII,
        "Number of students who have completed CII": CII_completed,
        "CII Completion Percentage (%)": CII_Percentage,
        "Career Hub Ready": Career_Hub_Ready,
        "Career Hub has..": Career_Hub_has,
        "Career Club is active?": Career_Club,
        "Baseline has been completed": Baseline_completed,
        "Give total number of Baseline conducted": Baseline_total,
        "Parent Teachers Meeting are being organised in school?": PTM,
        "Is Career Guidance session part of the timetable?": Timetable,
        "Does the Teacher Register have details of CII results?": Teacher_register,
        "Students have updated their career plan in the Pankh diaries?": Pankh_update,
        "Pankh Diary Updated": Pankh_Diary,
        "Group Counselling planned?": Group_counselling,
        "Counselling being done in school?": Counselling_done,
        "Give details discussions with nodal teachers during visit": Discussion,
        "Name of field team member": Field_member
    }
    st.session_state.batch.append(record)
    st.success("Entry added to batch.")

# ================= PREVIEW =================
if st.session_state.batch:
    st.subheader("Batch Preview (Multiple Entries)")
    st.dataframe(st.session_state.batch, use_container_width=True)

# ================= SUBMIT ALL =================
if st.button("🚀 Submit All Entries to Google Sheet"):
    success = 0
    for rec in st.session_state.batch:
        try:
            r = requests.post(API_URL, json=rec)
            if r.status_code == 200:
                success += 1
        except:
            pass

    st.success(f"{success} records successfully saved to Google Sheet.")
    st.session_state.batch.clear()
