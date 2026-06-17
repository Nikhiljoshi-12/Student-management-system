import streamlit as st
import json
from pathlib import Path

# ──────────────────────────────────────────────────────────────────────────
#  PAGE CONFIG
# ──────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="SchoolOS — Management System",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

DATABASE = "school_data.json"


# ──────────────────────────────────────────────────────────────────────────
#  DATA LAYER  (same logic as your OOP version, adapted for Streamlit state)
# ──────────────────────────────────────────────────────────────────────────
def load_data():
    if Path(DATABASE).exists():
        with open(DATABASE, "r") as f:
            content = f.read()
            if content:
                return json.loads(content)
    return {"students": [], "teachers": []}


def save_data(data):
    with open(DATABASE, "w") as f:
        json.dump(data, f, indent=4)


if "data" not in st.session_state:
    st.session_state.data = load_data()

data = st.session_state.data


def validate_email(email: str) -> bool:
    return "@" in email and "." in email


# ──────────────────────────────────────────────────────────────────────────
#  GLOBAL STYLES  — dark SchoolOS theme, high-contrast inputs & text
# ──────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500;600;700&display=swap');

:root {
    --bg-deep: #0B0E14;
    --bg-panel: #11151D;
    --card-bg: #FAFAF8;
    --card-bg-soft: #F1F0EC;
    --accent: #FF5A36;
    --accent-soft: #FFB199;
    --text-bright: #F5F5F2;
    --text-dim: #9098A8;
    --border-line: #232938;
    --success: #3DDC97;
}

/* ---------- App background ---------- */
.stApp {
    background: var(--bg-deep);
}

/* ---------- Sidebar ---------- */
section[data-testid="stSidebar"] {
    background: var(--bg-panel);
    border-right: 1px solid var(--border-line);
}
section[data-testid="stSidebar"] * {
    color: var(--text-bright) !important;
}

/* Sidebar nav radio styled as nav list */
section[data-testid="stSidebar"] .stRadio > label {
    display: none;
}
section[data-testid="stSidebar"] .stRadio [role="radiogroup"] {
    gap: 4px;
}
section[data-testid="stSidebar"] .stRadio [role="radiogroup"] label {
    background: transparent;
    border-radius: 10px;
    padding: 10px 14px !important;
    transition: background 0.15s ease;
    border: 1px solid transparent;
}
section[data-testid="stSidebar"] .stRadio [role="radiogroup"] label:hover {
    background: rgba(255,255,255,0.04);
}
section[data-testid="stSidebar"] .stRadio [role="radiogroup"] label[data-checked="true"] {
    background: rgba(255, 90, 54, 0.12);
    border: 1px solid rgba(255, 90, 54, 0.35);
}

/* ---------- Headings ---------- */
h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: var(--text-bright) !important;
    letter-spacing: -0.01em;
}
.brand-title {
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 700;
    font-size: 1.7rem;
    color: var(--text-bright);
    margin-bottom: 0;
    letter-spacing: -0.02em;
}
.brand-sub {
    color: var(--text-dim);
    font-size: 0.72rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-top: -6px;
    margin-bottom: 18px;
}

/* ---------- Generic body text on dark bg ---------- */
p, span, label, .stMarkdown, div[data-testid="stMarkdownContainer"] {
    color: var(--text-bright);
}
.stCaption, [data-testid="stCaptionContainer"] {
    color: var(--text-dim) !important;
}

/* ---------- Metric cards ---------- */
div[data-testid="stMetric"] {
    background: var(--card-bg);
    border-radius: 14px;
    padding: 18px 20px 14px 20px;
    border: 1px solid rgba(0,0,0,0.04);
    box-shadow: 0 6px 18px rgba(0,0,0,0.25);
}
div[data-testid="stMetric"] label {
    color: #6B7280 !important;
    font-weight: 600;
    text-transform: uppercase;
    font-size: 0.7rem !important;
    letter-spacing: 0.06em;
}
div[data-testid="stMetric"] div[data-testid="stMetricValue"] {
    color: #14171F !important;
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 700;
}

/* ---------- Custom record cards ---------- */
.record-card {
    background: var(--card-bg);
    border-radius: 12px;
    padding: 16px 20px;
    margin-bottom: 10px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    box-shadow: 0 4px 12px rgba(0,0,0,0.18);
}
.record-main {
    color: #14171F;
    font-weight: 600;
    font-size: 0.95rem;
}
.record-sub {
    color: #6B7280;
    font-size: 0.8rem;
    margin-top: 2px;
}
.pill {
    background: rgba(255, 90, 54, 0.12);
    color: var(--accent);
    font-weight: 700;
    font-size: 0.78rem;
    padding: 5px 12px;
    border-radius: 20px;
    white-space: nowrap;
}
.pill-green {
    background: rgba(61, 220, 151, 0.15);
    color: var(--success);
}

/* ---------- Section divider ---------- */
.section-label {
    color: var(--text-dim);
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 0.14em;
    font-weight: 600;
    border-left: 3px solid var(--accent);
    padding-left: 10px;
    margin: 28px 0 14px 0;
}

/* ---------- Form panel ---------- */
.form-panel {
    background: var(--bg-panel);
    border: 1px solid var(--border-line);
    border-radius: 16px;
    padding: 28px 30px;
}

/* ---------- Inputs: text/number — HIGH CONTRAST, always readable ---------- */
.stTextInput input, .stNumberInput input {
    background: #FFFFFF !important;
    color: #14171F !important;
    border: 1.5px solid #2A3140 !important;
    border-radius: 8px !important;
    font-size: 0.95rem !important;
    font-weight: 500 !important;
    padding: 10px 12px !important;
}
.stTextInput input::placeholder, .stNumberInput input::placeholder {
    color: #9098A8 !important;
}
.stTextInput input:focus, .stNumberInput input:focus {
    border: 1.5px solid var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(255, 90, 54, 0.18) !important;
}
.stTextInput label, .stNumberInput label, .stSelectbox label {
    color: var(--text-bright) !important;
    font-weight: 600 !important;
    font-size: 0.85rem !important;
    margin-bottom: 4px !important;
}

/* Selectbox */
.stSelectbox > div > div {
    background: #FFFFFF !important;
    border: 1.5px solid #2A3140 !important;
    border-radius: 8px !important;
}
.stSelectbox > div > div * {
    color: #14171F !important;
}

/* ---------- Buttons ---------- */
.stButton button {
    background: var(--accent) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
    padding: 10px 22px !important;
    transition: transform 0.1s ease, box-shadow 0.15s ease;
    box-shadow: 0 4px 14px rgba(255, 90, 54, 0.3);
}
.stButton button:hover {
    transform: translateY(-1px);
    box-shadow: 0 6px 18px rgba(255, 90, 54, 0.4);
}
.stButton button:active {
    transform: translateY(0px);
}

/* ---------- Alerts: force readable text on every variant ---------- */
div[data-testid="stAlert"] {
    border-radius: 10px !important;
    font-weight: 500 !important;
}
div[data-testid="stAlert"] p {
    color: inherit !important;
    font-weight: 500 !important;
}

/* success */
div[data-testid="stAlert"][class*="success"], .stSuccess {
    background: rgba(61, 220, 151, 0.12) !important;
}

/* Hide default streamlit chrome */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header[data-testid="stHeader"] {background: transparent;}

</style>
""", unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────────────────────
#  SIDEBAR — Brand + Navigation
# ──────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<p class="brand-title">🎓 SchoolOS</p>', unsafe_allow_html=True)
    st.markdown('<p class="brand-sub">Management System</p>', unsafe_allow_html=True)

    page = st.radio(
        "Navigate",
        [
            "📊  Dashboard",
            "📝  Register Student",
            "🧑‍🏫  Register Teacher",
            "✏️  Add Grade",
            "👤  Student Details",
            "🗂️  Teacher Details",
        ],
        label_visibility="collapsed",
    )

    st.markdown("---")
    st.caption(f"{len(data['students'])} students · {len(data['teachers'])} teachers")


# ──────────────────────────────────────────────────────────────────────────
#  HELPERS
# ──────────────────────────────────────────────────────────────────────────
def average_grade(grades: dict) -> float:
    if not grades:
        return 0.0
    return sum(grades.values()) / len(grades)


def find_student(roll_no: int):
    for s in data["students"]:
        if s["Roll_no"] == roll_no:
            return s
    return None


def find_teacher(emp_id: int):
    for t in data["teachers"]:
        if t["emp_id"] == emp_id:
            return t
    return None


# ──────────────────────────────────────────────────────────────────────────
#  PAGE: DASHBOARD
# ──────────────────────────────────────────────────────────────────────────
if page.startswith("📊"):
    st.markdown('<p class="brand-title" style="font-size:2.1rem;">SchoolOS</p>', unsafe_allow_html=True)
    st.markdown('<p class="brand-sub" style="margin-bottom:24px;">Management System</p>', unsafe_allow_html=True)

    all_grades = []
    for s in data["students"]:
        all_grades.extend(s.get("grades", {}).values())
    school_avg = round(sum(all_grades) / len(all_grades), 1) if all_grades else 0.0
    total_grade_entries = sum(len(s.get("grades", {})) for s in data["students"])

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Students", len(data["students"]))
    c2.metric("Teachers", len(data["teachers"]))
    c3.metric("Grades Recorded", total_grade_entries)
    c4.metric("School Average", f"{school_avg}" if all_grades else "—")

    col_left, col_right = st.columns(2)

    with col_left:
        st.markdown('<p class="section-label">Recent Students</p>', unsafe_allow_html=True)
        if data["students"]:
            for s in data["students"][::-1][:6]:
                avg = average_grade(s.get("grades", {}))
                avg_text = f"AVG {avg:.1f}" if s.get("grades") else "AVG —"
                st.markdown(f"""
                <div class="record-card">
                    <div>
                        <div class="record-main">{s['name']}</div>
                        <div class="record-sub">Roll #{s['Roll_no']} · Age {s['age']}</div>
                    </div>
                    <div class="pill">{avg_text}</div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.caption("No students registered yet.")

    with col_right:
        st.markdown('<p class="section-label">Recent Teachers</p>', unsafe_allow_html=True)
        if data["teachers"]:
            for t in data["teachers"][::-1][:6]:
                st.markdown(f"""
                <div class="record-card">
                    <div>
                        <div class="record-main">{t['name']}</div>
                        <div class="record-sub">ID: {t['emp_id']} · Age {t['age']}</div>
                    </div>
                    <div class="pill pill-green">{t['subject'].upper()}</div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.caption("No teachers registered yet.")


# ──────────────────────────────────────────────────────────────────────────
#  PAGE: REGISTER STUDENT
# ──────────────────────────────────────────────────────────────────────────
elif page.startswith("📝"):
    st.markdown('<p class="brand-title">Register Student</p>', unsafe_allow_html=True)
    st.markdown('<p class="brand-sub">Add a new student record</p>', unsafe_allow_html=True)

    with st.form("register_student_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        with c1:
            name = st.text_input("Full Name", placeholder="e.g. Bhaskar Sharma")
            age = st.number_input("Age", min_value=3, max_value=100, step=1, value=18)
        with c2:
            email = st.text_input("Email", placeholder="e.g. student@email.com")
            roll_no = st.number_input("Roll No", min_value=1, step=1, value=1)

        submitted = st.form_submit_button("Register Student")

        if submitted:
            if not name.strip():
                st.error("Name cannot be empty.")
            elif not validate_email(email):
                st.error("Invalid email — must contain '@' and '.'")
            elif find_student(int(roll_no)):
                st.error(f"Roll No {int(roll_no)} already exists!")
            else:
                data["students"].append({
                    "name": name.strip(),
                    "age": int(age),
                    "Email": email.strip(),
                    "Roll_no": int(roll_no),
                    "grades": {}
                })
                save_data(data)
                st.success(f"Student **{name}** registered successfully ✅")


# ──────────────────────────────────────────────────────────────────────────
#  PAGE: REGISTER TEACHER
# ──────────────────────────────────────────────────────────────────────────
elif page.startswith("🧑‍🏫"):
    st.markdown('<p class="brand-title">Register Teacher</p>', unsafe_allow_html=True)
    st.markdown('<p class="brand-sub">Add a new teacher record</p>', unsafe_allow_html=True)

    with st.form("register_teacher_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        with c1:
            name = st.text_input("Full Name", placeholder="e.g. Anjali Verma")
            age = st.number_input("Age", min_value=18, max_value=100, step=1, value=30)
            subject = st.text_input("Subject", placeholder="e.g. Mathematics")
        with c2:
            email = st.text_input("Email", placeholder="e.g. teacher@email.com")
            emp_id = st.number_input("Employee ID", min_value=1, step=1, value=1)

        submitted = st.form_submit_button("Register Teacher")

        if submitted:
            if not name.strip():
                st.error("Name cannot be empty.")
            elif not validate_email(email):
                st.error("Invalid email — must contain '@' and '.'")
            elif not subject.strip():
                st.error("Subject cannot be empty.")
            elif find_teacher(int(emp_id)):
                st.error(f"Teacher with Employee ID {int(emp_id)} already exists!")
            else:
                data["teachers"].append({
                    "name": name.strip(),
                    "age": int(age),
                    "Email": email.strip(),
                    "subject": subject.strip(),
                    "emp_id": int(emp_id)
                })
                save_data(data)
                st.success(f"Teacher **{name}** registered successfully ✅")


# ──────────────────────────────────────────────────────────────────────────
#  PAGE: ADD GRADE
# ──────────────────────────────────────────────────────────────────────────
elif page.startswith("✏️"):
    st.markdown('<p class="brand-title">Add Grade</p>', unsafe_allow_html=True)
    st.markdown('<p class="brand-sub">Record marks for a student</p>', unsafe_allow_html=True)

    with st.form("add_grade_form", clear_on_submit=True):
        c1, c2, c3 = st.columns(3)
        with c1:
            roll_no = st.number_input("Roll No", min_value=1, step=1, value=1)
        with c2:
            subject = st.text_input("Subject", placeholder="e.g. Physics")
        with c3:
            marks = st.number_input("Marks", min_value=0.0, max_value=100.0, step=0.5, value=0.0)

        submitted = st.form_submit_button("Add Grade")

        if submitted:
            student = find_student(int(roll_no))
            if not student:
                st.error(f"No student found with Roll No {int(roll_no)}.")
            elif not subject.strip():
                st.error("Subject cannot be empty.")
            else:
                student["grades"][subject.strip()] = marks
                save_data(data)
                st.success(f"Grade added for **{student['name']}** — {subject}: {marks} ✅")


# ──────────────────────────────────────────────────────────────────────────
#  PAGE: STUDENT DETAILS
# ──────────────────────────────────────────────────────────────────────────
elif page.startswith("👤"):
    st.markdown('<p class="brand-title">Student Details</p>', unsafe_allow_html=True)
    st.markdown('<p class="brand-sub">Look up a student by roll number</p>', unsafe_allow_html=True)

    roll_no = st.number_input("Roll No", min_value=1, step=1, value=1, key="lookup_roll")
    lookup = st.button("Show Details")

    if lookup:
        student = find_student(int(roll_no))
        if not student:
            st.error(f"No student found with Roll No {int(roll_no)}.")
        else:
            grades = student.get("grades", {})
            avg = average_grade(grades)

            st.markdown('<p class="section-label">Profile</p>', unsafe_allow_html=True)
            c1, c2, c3, c4 = st.columns(4)
            c1.metric("Name", student["name"])
            c2.metric("Roll No", student["Roll_no"])
            c3.metric("Age", student["age"])
            c4.metric("Average", f"{avg:.1f}" if grades else "—")

            st.markdown('<p class="section-label">Grades</p>', unsafe_allow_html=True)
            if grades:
                for subj, mark in grades.items():
                    st.markdown(f"""
                    <div class="record-card">
                        <div class="record-main">{subj}</div>
                        <div class="pill">{mark}</div>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.caption("No grades recorded yet for this student.")


# ──────────────────────────────────────────────────────────────────────────
#  PAGE: TEACHER DETAILS
# ──────────────────────────────────────────────────────────────────────────
elif page.startswith("🗂️"):
    st.markdown('<p class="brand-title">Teacher Details</p>', unsafe_allow_html=True)
    st.markdown('<p class="brand-sub">Look up a teacher by employee ID</p>', unsafe_allow_html=True)

    emp_id = st.number_input("Employee ID", min_value=1, step=1, value=1, key="lookup_emp")
    lookup = st.button("Show Details")

    if lookup:
        teacher = find_teacher(int(emp_id))
        if not teacher:
            st.error(f"No teacher found with Employee ID {int(emp_id)}.")
        else:
            st.markdown('<p class="section-label">Profile</p>', unsafe_allow_html=True)
            c1, c2, c3, c4 = st.columns(4)
            c1.metric("Name", teacher["name"])
            c2.metric("Employee ID", teacher["emp_id"])
            c3.metric("Age", teacher["age"])
            c4.metric("Subject", teacher["subject"])