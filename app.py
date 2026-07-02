import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import calendar
import json
import os
from PIL import Image
import base64
import hashlib
import uuid
import time

# Page configuration
st.set_page_config(
    page_title="Tuition Management Portal",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern SaaS look
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    * {
        font-family: 'Inter', sans-serif;
    }

    .main {
        background-color: #f8fafc;
    }

    .stApp {
        background-color: #f8fafc;
    }

    /* Sidebar styling */
    .css-1d391kg, .css-163ttbj {
        background-color: #1e293b !important;
    }

    .sidebar .sidebar-content {
        background-color: #1e293b;
    }

    /* Card styling */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 16px;
        padding: 20px;
        color: white;
        box-shadow: 0 10px 25px rgba(0,0,0,0.1);
        margin-bottom: 15px;
        transition: transform 0.3s ease;
    }

    .metric-card:hover {
        transform: translateY(-5px);
    }

    .metric-card.blue {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }

    .metric-card.green {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
    }

    .metric-card.orange {
        background: linear-gradient(135deg, #fc4a1a 0%, #f7b733 100%);
    }

    .metric-card.red {
        background: linear-gradient(135deg, #eb3349 0%, #f45c43 100%);
    }

    .metric-card.purple {
        background: linear-gradient(135deg, #7c3aed 0%, #a855f7 100%);
    }

    .metric-card.cyan {
        background: linear-gradient(135deg, #0891b2 0%, #22d3ee 100%);
    }

    .metric-value {
        font-size: 32px;
        font-weight: 700;
        margin: 0;
    }

    .metric-label {
        font-size: 14px;
        font-weight: 500;
        opacity: 0.9;
        margin: 0;
    }

    /* Table styling */
    .stDataFrame {
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
    }

    /* Button styling */
    .stButton>button {
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.3s ease;
    }

    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }

    /* Form styling */
    .stTextInput>div>div>input, .stSelectbox>div>div>select, .stDateInput>div>div>input {
        border-radius: 8px;
        border: 1px solid #e2e8f0;
    }

    /* Header styling */
    .dashboard-header {
        background: linear-gradient(135deg, #1e293b 0%, #334155 100%);
        color: white;
        padding: 30px;
        border-radius: 16px;
        margin-bottom: 30px;
        box-shadow: 0 10px 25px rgba(0,0,0,0.1);
    }

    .dashboard-header h1 {
        margin: 0;
        font-size: 28px;
        font-weight: 700;
    }

    .dashboard-header p {
        margin: 5px 0 0 0;
        opacity: 0.8;
        font-size: 14px;
    }

    /* Section styling */
    .section-title {
        font-size: 20px;
        font-weight: 700;
        color: #1e293b;
        margin: 30px 0 15px 0;
        padding-bottom: 10px;
        border-bottom: 2px solid #e2e8f0;
    }

    /* Status badges */
    .status-active {
        background-color: #dcfce7;
        color: #166534;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
    }

    .status-inactive {
        background-color: #fee2e2;
        color: #991b1b;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
    }

    .status-pending {
        background-color: #fef3c7;
        color: #92400e;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
    }

    .status-paid {
        background-color: #dcfce7;
        color: #166534;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
    }

    /* Login page */
    .login-container {
        max-width: 400px;
        margin: 0 auto;
        padding: 40px;
        background: white;
        border-radius: 20px;
        box-shadow: 0 20px 60px rgba(0,0,0,0.1);
    }

    .login-logo {
        text-align: center;
        margin-bottom: 30px;
    }

    .login-logo h2 {
        color: #1e293b;
        font-size: 24px;
        margin: 10px 0 0 0;
    }

    /* Chart container */
    .chart-container {
        background: white;
        border-radius: 16px;
        padding: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        margin-bottom: 20px;
    }

    /* Profile card */
    .profile-card {
        background: white;
        border-radius: 16px;
        padding: 30px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        text-align: center;
    }

    .profile-avatar {
        width: 120px;
        height: 120px;
        border-radius: 50%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 0 auto 20px;
        font-size: 48px;
        color: white;
        font-weight: 700;
    }

    /* Fee receipt */
    .receipt-container {
        background: white;
        border: 2px solid #e2e8f0;
        border-radius: 12px;
        padding: 40px;
        max-width: 600px;
        margin: 0 auto;
    }

    .receipt-header {
        text-align: center;
        border-bottom: 2px solid #1e293b;
        padding-bottom: 20px;
        margin-bottom: 20px;
    }

    .receipt-header h2 {
        color: #1e293b;
        margin: 0;
    }

    .receipt-details {
        margin: 20px 0;
    }

    .receipt-details table {
        width: 100%;
        border-collapse: collapse;
    }

    .receipt-details td {
        padding: 10px;
        border-bottom: 1px solid #e2e8f0;
    }

    .receipt-details td:first-child {
        font-weight: 600;
        color: #64748b;
    }

    .receipt-footer {
        margin-top: 30px;
        padding-top: 20px;
        border-top: 2px dashed #e2e8f0;
        text-align: center;
        color: #64748b;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False
if 'user_role' not in st.session_state:
    st.session_state.user_role = None
if 'user_name' not in st.session_state:
    st.session_state.user_name = None
if 'user_id' not in st.session_state:
    st.session_state.user_id = None
if 'page' not in st.session_state:
    st.session_state.page = 'dashboard'
if 'dark_mode' not in st.session_state:
    st.session_state.dark_mode = False
if 'notifications' not in st.session_state:
    st.session_state.notifications = []

# Data management functions
def load_data(filename):
    filepath = f"data/{filename}.json"
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            return json.load(f)
    return {}

def save_data(filename, data):
    filepath = f"data/{filename}.json"
    os.makedirs("data", exist_ok=True)
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2, default=str)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def generate_id(prefix):
    return f"{prefix}-{uuid.uuid4().hex[:8].upper()}"

def get_current_month():
    return datetime.now().strftime("%B %Y")

def get_current_date():
    return datetime.now().strftime("%Y-%m-%d")

# Initialize demo data
def init_demo_data():
    # Users
    users = {
        "admin": {
            "password": hash_password("admin123"),
            "role": "Admin",
            "name": "Admin User",
            "email": "admin@tuition.com",
            "phone": "0300-1234567"
        },
        "teacher1": {
            "password": hash_password("teacher123"),
            "role": "Teacher",
            "name": "Ahmed Khan",
            "email": "ahmed@tuition.com",
            "phone": "0301-2345678",
            "subjects": ["Mathematics", "Physics"],
            "qualification": "MSc Mathematics",
            "experience": "5 years"
        },
        "teacher2": {
            "password": hash_password("teacher123"),
            "role": "Teacher",
            "name": "Fatima Ali",
            "email": "fatima@tuition.com",
            "phone": "0302-3456789",
            "subjects": ["Chemistry", "Biology"],
            "qualification": "MSc Chemistry",
            "experience": "3 years"
        },
        "student1": {
            "password": hash_password("student123"),
            "role": "Student",
            "name": "Ali Hassan",
            "email": "ali@student.com",
            "phone": "0303-4567890",
            "parent_phone": "0304-5678901",
            "class": "10th Grade",
            "batch": "Morning Batch",
            "subjects": ["Mathematics", "Physics", "Chemistry"],
            "monthly_fee": 5000,
            "status": "Active",
            "admission_date": "2024-01-15"
        },
        "student2": {
            "password": hash_password("student123"),
            "role": "Student",
            "name": "Ayesha Noor",
            "email": "ayesha@student.com",
            "phone": "0305-6789012",
            "parent_phone": "0306-7890123",
            "class": "9th Grade",
            "batch": "Evening Batch",
            "subjects": ["Mathematics", "Biology", "English"],
            "monthly_fee": 4500,
            "status": "Active",
            "admission_date": "2024-02-01"
        },
        "parent1": {
            "password": hash_password("parent123"),
            "role": "Parent",
            "name": "Hassan Ahmed",
            "email": "hassan@parent.com",
            "phone": "0304-5678901",
            "children": ["student1"]
        },
        "parent2": {
            "password": hash_password("parent123"),
            "role": "Parent",
            "name": "Noor Fatima",
            "email": "noor@parent.com",
            "phone": "0306-7890123",
            "children": ["student2"]
        }
    }
    save_data("users", users)

    # Batches
    batches = {
        "batch1": {
            "id": "batch1",
            "name": "Morning Batch",
            "teacher": "Ahmed Khan",
            "subjects": ["Mathematics", "Physics"],
            "timing": "8:00 AM - 12:00 PM",
            "room": "Room 101",
            "capacity": 30,
            "students": ["student1"],
            "status": "Active"
        },
        "batch2": {
            "id": "batch2",
            "name": "Evening Batch",
            "teacher": "Fatima Ali",
            "subjects": ["Chemistry", "Biology"],
            "timing": "4:00 PM - 8:00 PM",
            "room": "Room 102",
            "capacity": 25,
            "students": ["student2"],
            "status": "Active"
        },
        "batch3": {
            "id": "batch3",
            "name": "Weekend Batch",
            "teacher": "Ahmed Khan",
            "subjects": ["Mathematics", "Chemistry"],
            "timing": "10:00 AM - 2:00 PM",
            "room": "Room 103",
            "capacity": 20,
            "students": [],
            "status": "Active"
        }
    }
    save_data("batches", batches)

    # Subjects
    subjects = {
        "sub1": {"id": "sub1", "name": "Mathematics", "teacher": "Ahmed Khan", "status": "Active"},
        "sub2": {"id": "sub2", "name": "Physics", "teacher": "Ahmed Khan", "status": "Active"},
        "sub3": {"id": "sub3", "name": "Chemistry", "teacher": "Fatima Ali", "status": "Active"},
        "sub4": {"id": "sub4", "name": "Biology", "teacher": "Fatima Ali", "status": "Active"},
        "sub5": {"id": "sub5", "name": "English", "teacher": "Fatima Ali", "status": "Active"},
        "sub6": {"id": "sub6", "name": "Computer Science", "teacher": "Ahmed Khan", "status": "Active"}
    }
    save_data("subjects", subjects)

    # Fees
    fees = {
        "fee1": {
            "id": "fee1",
            "student_id": "student1",
            "student_name": "Ali Hassan",
            "month": "July 2026",
            "amount": 5000,
            "discount": 0,
            "fine": 0,
            "total": 5000,
            "paid": 5000,
            "balance": 0,
            "status": "Paid",
            "due_date": "2026-07-05",
            "payment_date": "2026-07-01",
            "payment_method": "Cash",
            "receipt_no": "RCP-2026-001"
        },
        "fee2": {
            "id": "fee2",
            "student_id": "student2",
            "student_name": "Ayesha Noor",
            "month": "July 2026",
            "amount": 4500,
            "discount": 500,
            "fine": 0,
            "total": 4000,
            "paid": 0,
            "balance": 4000,
            "status": "Pending",
            "due_date": "2026-07-05",
            "payment_date": None,
            "payment_method": None,
            "receipt_no": None
        }
    }
    save_data("fees", fees)

    # Attendance
    attendance = {}
    for i in range(1, 8):
        date = f"2026-07-{i:02d}"
        attendance[date] = {
            "student1": {"status": "Present", "marked_by": "Ahmed Khan"},
            "student2": {"status": "Present" if i % 2 == 0 else "Absent", "marked_by": "Fatima Ali"}
        }
    save_data("attendance", attendance)

    # Homework
    homework = {
        "hw1": {
            "id": "hw1",
            "title": "Algebra Exercises",
            "subject": "Mathematics",
            "teacher": "Ahmed Khan",
            "batch": "Morning Batch",
            "description": "Complete exercises 1-20 from Chapter 5",
            "due_date": "2026-07-10",
            "status": "Active",
            "created_at": "2026-07-01"
        },
        "hw2": {
            "id": "hw2",
            "title": "Chemical Equations",
            "subject": "Chemistry",
            "teacher": "Fatima Ali",
            "batch": "Evening Batch",
            "description": "Balance the following chemical equations",
            "due_date": "2026-07-08",
            "status": "Active",
            "created_at": "2026-07-02"
        }
    }
    save_data("homework", homework)

    # Results
    results = {
        "res1": {
            "id": "res1",
            "student_id": "student1",
            "student_name": "Ali Hassan",
            "exam_type": "Monthly Test",
            "subject": "Mathematics",
            "obtained_marks": 85,
            "total_marks": 100,
            "percentage": 85,
            "grade": "A",
            "remarks": "Excellent performance",
            "date": "2026-06-25"
        },
        "res2": {
            "id": "res2",
            "student_id": "student2",
            "student_name": "Ayesha Noor",
            "exam_type": "Monthly Test",
            "subject": "Chemistry",
            "obtained_marks": 78,
            "total_marks": 100,
            "percentage": 78,
            "grade": "B+",
            "remarks": "Good effort",
            "date": "2026-06-25"
        }
    }
    save_data("results", results)

    # Notifications
    notifications = {
        "notif1": {
            "id": "notif1",
            "title": "Fee Reminder",
            "message": "Your tuition fee of Rs.5000 is due on 5 July.",
            "type": "Fee Reminder",
            "target": "student2",
            "date": "2026-07-02",
            "read": False
        },
        "notif2": {
            "id": "notif2",
            "title": "Exam Schedule",
            "message": "Monthly test scheduled for 15 July 2026.",
            "type": "Exam Schedule",
            "target": "all",
            "date": "2026-07-01",
            "read": False
        },
        "notif3": {
            "id": "notif3",
            "title": "Holiday Notice",
            "message": "Institute will remain closed on 14 August 2026.",
            "type": "Holiday",
            "target": "all",
            "date": "2026-07-01",
            "read": False
        }
    }
    save_data("notifications", notifications)

    # Settings
    settings = {
        "institute_name": "Excellence Tuition Center",
        "institute_logo": "",
        "address": "123 Education Street, Karachi",
        "phone": "021-12345678",
        "email": "info@excellencetuition.com",
        "website": "www.excellencetuition.com",
        "bank_details": "Bank: HBL, Account: 1234567890",
        "fee_due_date": 5,
        "receipt_prefix": "RCP",
        "currency": "PKR",
        "timezone": "Asia/Karachi"
    }
    save_data("settings", settings)

    # Activity Logs
    logs = [
        {"action": "System initialized", "user": "System", "timestamp": "2026-07-02 22:00:00"},
        {"action": "Admin logged in", "user": "admin", "timestamp": "2026-07-02 22:05:00"},
        {"action": "Fee record created for Ali Hassan", "user": "System", "timestamp": "2026-07-01 00:00:00"}
    ]
    save_data("logs", logs)

# Initialize data on first run
if not os.path.exists("data/users.json"):
    init_demo_data()

# Authentication functions
def login(username, password):
    users = load_data("users")
    if username in users:
        if users[username]["password"] == hash_password(password):
            return True, users[username]["role"], users[username]["name"], username
    return False, None, None, None

def logout():
    st.session_state.authenticated = False
    st.session_state.user_role = None
    st.session_state.user_name = None
    st.session_state.user_id = None
    st.session_state.page = 'dashboard'
    st.rerun()

# Navigation functions
def set_page(page_name):
    st.session_state.page = page_name
    st.rerun()

# UI Components
def render_login_page():
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.markdown("""
        <div class="login-container">
            <div class="login-logo">
                <div style="font-size: 60px;">📚</div>
                <h2>Tuition Management Portal</h2>
                <p style="color: #64748b; margin-top: 5px;">Sign in to your account</p>
            </div>
        </div>
        """, unsafe_allow_html=True)

        with st.form("login_form"):
            username = st.text_input("Username", placeholder="Enter username")
            password = st.text_input("Password", type="password", placeholder="Enter password")
            remember = st.checkbox("Remember Me")

            col_login, col_forgot = st.columns([1, 1])
            with col_login:
                submit = st.form_submit_button("Sign In", use_container_width=True)
            with col_forgot:
                st.markdown("<div style='text-align: right; padding-top: 10px;'><a href='#' style='color: #667eea; text-decoration: none; font-size: 14px;'>Forgot Password?</a></div>", unsafe_allow_html=True)

            if submit:
                if username and password:
                    success, role, name, user_id = login(username, password)
                    if success:
                        st.session_state.authenticated = True
                        st.session_state.user_role = role
                        st.session_state.user_name = name
                        st.session_state.user_id = user_id
                        st.success(f"Welcome back, {name}!")
                        time.sleep(1)
                        st.rerun()
                    else:
                        st.error("Invalid username or password!")
                else:
                    st.warning("Please fill in all fields!")

        st.markdown("""
        <div style="text-align: center; margin-top: 20px; color: #64748b; font-size: 14px;">
            <p><strong>Demo Credentials:</strong></p>
            <p>Admin: admin / admin123</p>
            <p>Teacher: teacher1 / teacher123</p>
            <p>Student: student1 / student123</p>
            <p>Parent: parent1 / parent123</p>
        </div>
        """, unsafe_allow_html=True)

def render_sidebar():
    with st.sidebar:
        st.markdown(f"""
        <div style="text-align: center; padding: 20px 0; border-bottom: 1px solid #334155;">
            <div style="font-size: 40px;">📚</div>
            <h3 style="color: white; margin: 10px 0 0 0; font-size: 18px;">Tuition Portal</h3>
            <p style="color: #94a3b8; margin: 5px 0 0 0; font-size: 12px;">{st.session_state.user_role}</p>
        </div>
        """, unsafe_allow_html=True)

        # User info
        st.markdown(f"""
        <div style="padding: 15px; background: #334155; border-radius: 10px; margin: 15px 0;">
            <p style="color: white; margin: 0; font-weight: 600;">{st.session_state.user_name}</p>
            <p style="color: #94a3b8; margin: 5px 0 0 0; font-size: 12px;">{st.session_state.user_id}</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<hr style='border-color: #334155; margin: 10px 0;'>", unsafe_allow_html=True)

        # Navigation based on role
        role = st.session_state.user_role

        if st.button("📊 Dashboard", use_container_width=True, 
                    type="primary" if st.session_state.page == 'dashboard' else "secondary"):
            set_page('dashboard')

        if role == "Admin":
            if st.button("👨‍🎓 Students", use_container_width=True,
                        type="primary" if st.session_state.page == 'students' else "secondary"):
                set_page('students')
            if st.button("👨‍🏫 Teachers", use_container_width=True,
                        type="primary" if st.session_state.page == 'teachers' else "secondary"):
                set_page('teachers')
            if st.button("👨‍👩‍👧 Parents", use_container_width=True,
                        type="primary" if st.session_state.page == 'parents' else "secondary"):
                set_page('parents')
            if st.button("📦 Batches", use_container_width=True,
                        type="primary" if st.session_state.page == 'batches' else "secondary"):
                set_page('batches')
            if st.button("📖 Subjects", use_container_width=True,
                        type="primary" if st.session_state.page == 'subjects' else "secondary"):
                set_page('subjects')

        if role in ["Admin", "Teacher"]:
            if st.button("💰 Fee Management", use_container_width=True,
                        type="primary" if st.session_state.page == 'fees' else "secondary"):
                set_page('fees')
            if st.button("📋 Attendance", use_container_width=True,
                        type="primary" if st.session_state.page == 'attendance' else "secondary"):
                set_page('attendance')
            if st.button("📝 Homework", use_container_width=True,
                        type="primary" if st.session_state.page == 'homework' else "secondary"):
                set_page('homework')
            if st.button("📊 Results", use_container_width=True,
                        type="primary" if st.session_state.page == 'results' else "secondary"):
                set_page('results')

        if role == "Student":
            if st.button("📋 My Attendance", use_container_width=True,
                        type="primary" if st.session_state.page == 'my_attendance' else "secondary"):
                set_page('my_attendance')
            if st.button("💰 My Fees", use_container_width=True,
                        type="primary" if st.session_state.page == 'my_fees' else "secondary"):
                set_page('my_fees')
            if st.button("📝 My Homework", use_container_width=True,
                        type="primary" if st.session_state.page == 'my_homework' else "secondary"):
                set_page('my_homework')
            if st.button("📊 My Results", use_container_width=True,
                        type="primary" if st.session_state.page == 'my_results' else "secondary"):
                set_page('my_results')

        if role == "Parent":
            if st.button("👨‍🎓 My Children", use_container_width=True,
                        type="primary" if st.session_state.page == 'my_children' else "secondary"):
                set_page('my_children')
            if st.button("💰 Fee Status", use_container_width=True,
                        type="primary" if st.session_state.page == 'parent_fees' else "secondary"):
                set_page('parent_fees')

        if role == "Admin":
            if st.button("📢 Notifications", use_container_width=True,
                        type="primary" if st.session_state.page == 'notifications' else "secondary"):
                set_page('notifications')
            if st.button("📈 Reports", use_container_width=True,
                        type="primary" if st.session_state.page == 'reports' else "secondary"):
                set_page('reports')
            if st.button("⚙️ Settings", use_container_width=True,
                        type="primary" if st.session_state.page == 'settings' else "secondary"):
                set_page('settings')

        st.markdown("<hr style='border-color: #334155; margin: 10px 0;'>", unsafe_allow_html=True)

        if st.button("👤 Profile", use_container_width=True,
                    type="primary" if st.session_state.page == 'profile' else "secondary"):
            set_page('profile')

        if st.button("🚪 Logout", use_container_width=True, type="secondary"):
            logout()

def render_dashboard():
    st.markdown("""
    <div class="dashboard-header">
        <h1>📊 Dashboard Overview</h1>
        <p>Welcome back! Here's what's happening in your institute today.</p>
    </div>
    """, unsafe_allow_html=True)

    users = load_data("users")
    fees = load_data("fees")
    batches = load_data("batches")
    attendance = load_data("attendance")

    # Calculate metrics
    total_students = sum(1 for u in users.values() if u.get("role") == "Student")
    active_students = sum(1 for u in users.values() if u.get("role") == "Student" and u.get("status") == "Active")
    total_teachers = sum(1 for u in users.values() if u.get("role") == "Teacher")
    total_parents = sum(1 for u in users.values() if u.get("role") == "Parent")
    total_batches = len(batches)

    total_income = sum(f["paid"] for f in fees.values())
    pending_fees = sum(f["balance"] for f in fees.values() if f["status"] == "Pending")
    paid_fees = sum(f["paid"] for f in fees.values() if f["status"] == "Paid")

    today = get_current_date()
    today_attendance = sum(1 for date, records in attendance.items() if date == today 
                          for r in records.values() if r["status"] == "Present")

    # Metric Cards
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="metric-card blue">
            <p class="metric-label">Total Students</p>
            <p class="metric-value">{total_students}</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="metric-card green">
            <p class="metric-label">Active Students</p>
            <p class="metric-value">{active_students}</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="metric-card orange">
            <p class="metric-label">Total Teachers</p>
            <p class="metric-value">{total_teachers}</p>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="metric-card purple">
            <p class="metric-label">Total Batches</p>
            <p class="metric-value">{total_batches}</p>
        </div>
        """, unsafe_allow_html=True)

    col5, col6, col7, col8 = st.columns(4)

    with col5:
        st.markdown(f"""
        <div class="metric-card cyan">
            <p class="metric-label">Total Parents</p>
            <p class="metric-value">{total_parents}</p>
        </div>
        """, unsafe_allow_html=True)

    with col6:
        st.markdown(f"""
        <div class="metric-card blue">
            <p class="metric-label">Monthly Income</p>
            <p class="metric-value">Rs.{total_income:,}</p>
        </div>
        """, unsafe_allow_html=True)

    with col7:
        st.markdown(f"""
        <div class="metric-card red">
            <p class="metric-label">Pending Fees</p>
            <p class="metric-value">Rs.{pending_fees:,}</p>
        </div>
        """, unsafe_allow_html=True)

    with col8:
        st.markdown(f"""
        <div class="metric-card green">
            <p class="metric-label">Paid Fees</p>
            <p class="metric-value">Rs.{paid_fees:,}</p>
        </div>
        """, unsafe_allow_html=True)

    # Charts
    st.markdown('<div class="section-title">📈 Analytics</div>', unsafe_allow_html=True)

    col_chart1, col_chart2 = st.columns(2)

    with col_chart1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("Monthly Income Trend")
        months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul"]
        income_data = [45000, 52000, 48000, 55000, 60000, 58000, total_income]
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=months, y=income_data,
            mode='lines+markers',
            line=dict(color='#667eea', width=3),
            marker=dict(size=8, color='#764ba2'),
            fill='tozeroy',
            fillcolor='rgba(102, 126, 234, 0.1)'
        ))
        fig.update_layout(
            plot_bgcolor='white',
            paper_bgcolor='white',
            margin=dict(l=20, r=20, t=20, b=20),
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor='#f1f5f9')
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_chart2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("Fee Collection Status")
        fee_status = ["Paid", "Pending", "Overdue"]
        fee_values = [paid_fees, pending_fees, 0]
        colors = ['#11998e', '#f7b733', '#eb3349']
        fig = go.Figure(data=[go.Pie(
            labels=fee_status,
            values=fee_values,
            hole=0.5,
            marker_colors=colors,
            textinfo='label+percent',
            textfont_size=14
        )])
        fig.update_layout(
            plot_bgcolor='white',
            paper_bgcolor='white',
            margin=dict(l=20, r=20, t=20, b=20),
            showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # Recent Activity
    col_act1, col_act2 = st.columns(2)

    with col_act1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("📋 Recent Fee Payments")
        fees_df = pd.DataFrame([
            {"Student": f["student_name"], "Amount": f"Rs.{f['paid']:,}", 
             "Status": f["status"], "Date": f.get("payment_date", "-")}
            for f in fees.values()
        ])
        st.dataframe(fees_df, use_container_width=True, hide_index=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_act2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("🔔 Recent Notifications")
        notifications = load_data("notifications")
        notif_df = pd.DataFrame([
            {"Title": n["title"], "Type": n["type"], "Date": n["date"]}
            for n in list(notifications.values())[:5]
        ])
        st.dataframe(notif_df, use_container_width=True, hide_index=True)
        st.markdown('</div>', unsafe_allow_html=True)

def render_students():
    st.markdown("""
    <div class="dashboard-header">
        <h1>👨‍🎓 Student Management</h1>
        <p>Manage all student records, admissions, and profiles.</p>
    </div>
    """, unsafe_allow_html=True)

    users = load_data("users")
    students = {k: v for k, v in users.items() if v.get("role") == "Student"}

    tab1, tab2, tab3 = st.tabs(["📋 All Students", "➕ Add Student", "🔍 Search"])

    with tab1:
        if students:
            df = pd.DataFrame([
                {
                    "ID": k,
                    "Name": v["name"],
                    "Class": v.get("class", "-"),
                    "Batch": v.get("batch", "-"),
                    "Phone": v.get("phone", "-"),
                    "Monthly Fee": f"Rs.{v.get('monthly_fee', 0):,}",
                    "Status": v.get("status", "Active")
                }
                for k, v in students.items()
            ])

            def color_status(val):
                if val == "Active":
                    return 'background-color: #dcfce7; color: #166534'
                else:
                    return 'background-color: #fee2e2; color: #991b1b'

            styled_df = df.style.applymap(color_status, subset=['Status'])
            st.dataframe(styled_df, use_container_width=True, hide_index=True)

            st.markdown("<br>", unsafe_allow_html=True)
            col1, col2, col3 = st.columns(3)
            with col1:
                if st.button("📝 Edit Selected", use_container_width=True):
                    st.info("Select a student from the table to edit")
            with col2:
                if st.button("🗑️ Delete Selected", use_container_width=True):
                    st.warning("This action cannot be undone!")
            with col3:
                if st.button("📄 Export to Excel", use_container_width=True):
                    st.success("Students exported successfully!")
        else:
            st.info("No students found. Add students to get started.")

    with tab2:
        with st.form("add_student_form"):
            st.subheader("Student Registration Form")

            col1, col2 = st.columns(2)
            with col1:
                name = st.text_input("Full Name *")
                father_name = st.text_input("Father's Name")
                mother_name = st.text_input("Mother's Name")
                gender = st.selectbox("Gender", ["Male", "Female", "Other"])
                dob = st.date_input("Date of Birth")
                cnic = st.text_input("CNIC/B-Form")

            with col2:
                phone = st.text_input("Phone Number *")
                parent_phone = st.text_input("Parent Phone")
                email = st.text_input("Email")
                address = st.text_area("Address")
                admission_date = st.date_input("Admission Date", value=datetime.now())

            col3, col4 = st.columns(2)
            with col3:
                student_class = st.selectbox("Class", ["9th Grade", "10th Grade", "11th Grade", "12th Grade", "FSc", "FA"])
                batch = st.selectbox("Batch", ["Morning Batch", "Evening Batch", "Weekend Batch"])
                subjects = st.multiselect("Subjects", ["Mathematics", "Physics", "Chemistry", "Biology", "English", "Computer Science"])

            with col4:
                monthly_fee = st.number_input("Monthly Fee (Rs.)", min_value=0, value=5000)
                discount = st.number_input("Discount (Rs.)", min_value=0, value=0)
                emergency_contact = st.text_input("Emergency Contact")
                status = st.selectbox("Status", ["Active", "Inactive", "Suspended"])

            submitted = st.form_submit_button("Register Student", use_container_width=True)

            if submitted:
                if name and phone:
                    student_id = generate_id("STD")
                    users[student_id] = {
                        "password": hash_password("student123"),
                        "role": "Student",
                        "name": name,
                        "email": email,
                        "phone": phone,
                        "parent_phone": parent_phone,
                        "father_name": father_name,
                        "mother_name": mother_name,
                        "gender": gender,
                        "dob": str(dob),
                        "cnic": cnic,
                        "address": address,
                        "admission_date": str(admission_date),
                        "class": student_class,
                        "batch": batch,
                        "subjects": subjects,
                        "monthly_fee": monthly_fee,
                        "discount": discount,
                        "emergency_contact": emergency_contact,
                        "status": status
                    }
                    save_data("users", users)
                    st.success(f"Student '{name}' registered successfully! ID: {student_id}")
                else:
                    st.error("Please fill in all required fields!")

    with tab3:
        search_term = st.text_input("Search by Name, ID, Phone, or Class")
        if search_term:
            filtered = {k: v for k, v in students.items() 
                       if search_term.lower() in v["name"].lower() 
                       or search_term.lower() in k.lower()
                       or search_term in v.get("phone", "")
                       or search_term.lower() in v.get("class", "").lower()}

            if filtered:
                df = pd.DataFrame([
                    {"ID": k, "Name": v["name"], "Class": v.get("class", "-"), 
                     "Phone": v.get("phone", "-"), "Status": v.get("status", "Active")}
                    for k, v in filtered.items()
                ])
                st.dataframe(df, use_container_width=True, hide_index=True)
            else:
                st.info("No students found matching your search.")

def render_teachers():
    st.markdown("""
    <div class="dashboard-header">
        <h1>👨‍🏫 Teacher Management</h1>
        <p>Manage teacher profiles, assignments, and schedules.</p>
    </div>
    """, unsafe_allow_html=True)

    users = load_data("users")
    teachers = {k: v for k, v in users.items() if v.get("role") == "Teacher"}

    tab1, tab2 = st.tabs(["📋 All Teachers", "➕ Add Teacher"])

    with tab1:
        if teachers:
            df = pd.DataFrame([
                {
                    "ID": k,
                    "Name": v["name"],
                    "Email": v.get("email", "-"),
                    "Phone": v.get("phone", "-"),
                    "Qualification": v.get("qualification", "-"),
                    "Experience": v.get("experience", "-"),
                    "Subjects": ", ".join(v.get("subjects", []))
                }
                for k, v in teachers.items()
            ])
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("No teachers found.")

    with tab2:
        with st.form("add_teacher_form"):
            st.subheader("Add New Teacher")

            col1, col2 = st.columns(2)
            with col1:
                name = st.text_input("Full Name *")
                phone = st.text_input("Phone Number *")
                email = st.text_input("Email")
                qualification = st.text_input("Qualification")

            with col2:
                experience = st.text_input("Experience")
                subjects = st.multiselect("Subjects", ["Mathematics", "Physics", "Chemistry", "Biology", "English", "Computer Science"])
                salary = st.number_input("Salary (Rs.)", min_value=0, value=30000)
                joining_date = st.date_input("Joining Date")

            address = st.text_area("Address")

            submitted = st.form_submit_button("Add Teacher", use_container_width=True)

            if submitted:
                if name and phone:
                    teacher_id = generate_id("TCH")
                    users[teacher_id] = {
                        "password": hash_password("teacher123"),
                        "role": "Teacher",
                        "name": name,
                        "email": email,
                        "phone": phone,
                        "qualification": qualification,
                        "experience": experience,
                        "subjects": subjects,
                        "salary": salary,
                        "joining_date": str(joining_date),
                        "address": address
                    }
                    save_data("users", users)
                    st.success(f"Teacher '{name}' added successfully! ID: {teacher_id}")
                else:
                    st.error("Please fill in all required fields!")

def render_parents():
    st.markdown("""
    <div class="dashboard-header">
        <h1>👨‍👩‍👧 Parent Management</h1>
        <p>Manage parent accounts and their associated children.</p>
    </div>
    """, unsafe_allow_html=True)

    users = load_data("users")
    parents = {k: v for k, v in users.items() if v.get("role") == "Parent"}

    if parents:
        df = pd.DataFrame([
            {
                "ID": k,
                "Name": v["name"],
                "Email": v.get("email", "-"),
                "Phone": v.get("phone", "-"),
                "Children": ", ".join(v.get("children", []))
            }
            for k, v in parents.items()
        ])
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("No parents found.")

def render_batches():
    st.markdown("""
    <div class="dashboard-header">
        <h1>📦 Batch Management</h1>
        <p>Create and manage class batches, schedules, and capacity.</p>
    </div>
    """, unsafe_allow_html=True)

    batches = load_data("batches")

    tab1, tab2 = st.tabs(["📋 All Batches", "➕ Create Batch"])

    with tab1:
        if batches:
            df = pd.DataFrame([
                {
                    "ID": v["id"],
                    "Name": v["name"],
                    "Teacher": v.get("teacher", "-"),
                    "Subjects": ", ".join(v.get("subjects", [])),
                    "Timing": v.get("timing", "-"),
                    "Room": v.get("room", "-"),
                    "Capacity": v.get("capacity", 0),
                    "Students": len(v.get("students", [])),
                    "Status": v.get("status", "Active")
                }
                for v in batches.values()
            ])
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("No batches found.")

    with tab2:
        with st.form("create_batch_form"):
            st.subheader("Create New Batch")

            col1, col2 = st.columns(2)
            with col1:
                name = st.text_input("Batch Name *")
                teacher = st.selectbox("Teacher", ["Ahmed Khan", "Fatima Ali"])
                subjects = st.multiselect("Subjects", ["Mathematics", "Physics", "Chemistry", "Biology", "English", "Computer Science"])

            with col2:
                timing = st.text_input("Timing (e.g., 8:00 AM - 12:00 PM)")
                room = st.text_input("Room")
                capacity = st.number_input("Capacity", min_value=1, value=30)

            submitted = st.form_submit_button("Create Batch", use_container_width=True)

            if submitted:
                if name:
                    batch_id = generate_id("BCH")
                    batches[batch_id] = {
                        "id": batch_id,
                        "name": name,
                        "teacher": teacher,
                        "subjects": subjects,
                        "timing": timing,
                        "room": room,
                        "capacity": capacity,
                        "students": [],
                        "status": "Active"
                    }
                    save_data("batches", batches)
                    st.success(f"Batch '{name}' created successfully! ID: {batch_id}")
                else:
                    st.error("Please enter a batch name!")

def render_subjects():
    st.markdown("""
    <div class="dashboard-header">
        <h1>📖 Subject Management</h1>
        <p>Manage subjects and assign teachers.</p>
    </div>
    """, unsafe_allow_html=True)

    subjects = load_data("subjects")

    tab1, tab2 = st.tabs(["📋 All Subjects", "➕ Add Subject"])

    with tab1:
        if subjects:
            df = pd.DataFrame([
                {"ID": v["id"], "Name": v["name"], "Teacher": v.get("teacher", "-"), "Status": v.get("status", "Active")}
                for v in subjects.values()
            ])
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("No subjects found.")

    with tab2:
        with st.form("add_subject_form"):
            st.subheader("Add New Subject")
            name = st.text_input("Subject Name *")
            teacher = st.selectbox("Assign Teacher", ["Ahmed Khan", "Fatima Ali"])

            submitted = st.form_submit_button("Add Subject", use_container_width=True)

            if submitted:
                if name:
                    sub_id = generate_id("SUB")
                    subjects[sub_id] = {
                        "id": sub_id,
                        "name": name,
                        "teacher": teacher,
                        "status": "Active"
                    }
                    save_data("subjects", subjects)
                    st.success(f"Subject '{name}' added successfully!")
                else:
                    st.error("Please enter a subject name!")

def render_fees():
    st.markdown("""
    <div class="dashboard-header">
        <h1>💰 Fee Management</h1>
        <p>Manage fee records, payments, and generate receipts.</p>
    </div>
    """, unsafe_allow_html=True)

    fees = load_data("fees")
    users = load_data("users")

    tab1, tab2, tab3, tab4 = st.tabs(["📋 All Fees", "➕ Record Payment", "📄 Generate Receipt", "⚙️ Auto Generate"])

    with tab1:
        if fees:
            df = pd.DataFrame([
                {
                    "Receipt No": v.get("receipt_no", "-"),
                    "Student": v["student_name"],
                    "Month": v["month"],
                    "Amount": f"Rs.{v['amount']:,}",
                    "Discount": f"Rs.{v.get('discount', 0):,}",
                    "Total": f"Rs.{v['total']:,}",
                    "Paid": f"Rs.{v['paid']:,}",
                    "Balance": f"Rs.{v['balance']:,}",
                    "Status": v["status"],
                    "Due Date": v["due_date"]
                }
                for v in fees.values()
            ])
            st.dataframe(df, use_container_width=True, hide_index=True)

            total_pending = sum(f["balance"] for f in fees.values() if f["status"] == "Pending")
            total_paid = sum(f["paid"] for f in fees.values() if f["status"] == "Paid")

            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Total Pending", f"Rs.{total_pending:,}")
            with col2:
                st.metric("Total Collected", f"Rs.{total_paid:,}")
            with col3:
                st.metric("Total Fees", f"Rs.{total_pending + total_paid:,}")
        else:
            st.info("No fee records found.")

    with tab2:
        with st.form("record_payment_form"):
            st.subheader("Record Fee Payment")

            students = {k: v["name"] for k, v in users.items() if v.get("role") == "Student"}
            student_id = st.selectbox("Select Student", options=list(students.keys()), format_func=lambda x: students[x])

            col1, col2 = st.columns(2)
            with col1:
                amount = st.number_input("Amount Paid (Rs.)", min_value=0, value=5000)
                payment_method = st.selectbox("Payment Method", ["Cash", "Bank Transfer", "EasyPaisa", "JazzCash", "Card"])

            with col2:
                month = st.selectbox("Month", ["January", "February", "March", "April", "May", "June", 
                                               "July", "August", "September", "October", "November", "December"])
                year = st.selectbox("Year", [2024, 2025, 2026, 2027])

            transaction_no = st.text_input("Transaction Number (optional)")
            notes = st.text_area("Notes")

            submitted = st.form_submit_button("Record Payment", use_container_width=True)

            if submitted:
                receipt_no = f"RCP-{year}-{len(fees)+1:03d}"
                fee_id = generate_id("FEE")
                fees[fee_id] = {
                    "id": fee_id,
                    "student_id": student_id,
                    "student_name": students[student_id],
                    "month": f"{month} {year}",
                    "amount": amount,
                    "discount": 0,
                    "fine": 0,
                    "total": amount,
                    "paid": amount,
                    "balance": 0,
                    "status": "Paid",
                    "due_date": f"{year}-{list(calendar.month_name).index(month):02d}-05",
                    "payment_date": get_current_date(),
                    "payment_method": payment_method,
                    "transaction_no": transaction_no,
                    "receipt_no": receipt_no,
                    "notes": notes
                }
                save_data("fees", fees)
                st.success(f"Payment recorded! Receipt No: {receipt_no}")

    with tab3:
        st.subheader("Generate Fee Receipt")
        receipt_no = st.text_input("Enter Receipt Number")

        if receipt_no:
            fee = next((f for f in fees.values() if f.get("receipt_no") == receipt_no), None)
            if fee:
                settings = load_data("settings")
                st.markdown(f"""
                <div class="receipt-container">
                    <div class="receipt-header">
                        <h2>{settings.get('institute_name', 'Tuition Center')}</h2>
                        <p>{settings.get('address', '')}</p>
                        <p>Phone: {settings.get('phone', '')} | Email: {settings.get('email', '')}</p>
                        <h3 style="margin-top: 15px; color: #667eea;">FEE RECEIPT</h3>
                    </div>

                    <div class="receipt-details">
                        <table>
                            <tr><td>Receipt No:</td><td>{fee['receipt_no']}</td></tr>
                            <tr><td>Date:</td><td>{fee.get('payment_date', '-')}</td></tr>
                            <tr><td>Student Name:</td><td>{fee['student_name']}</td></tr>
                            <tr><td>Student ID:</td><td>{fee['student_id']}</td></tr>
                            <tr><td>Month:</td><td>{fee['month']}</td></tr>
                            <tr><td>Amount:</td><td>Rs.{fee['amount']:,}</td></tr>
                            <tr><td>Discount:</td><td>Rs.{fee.get('discount', 0):,}</td></tr>
                            <tr><td>Fine:</td><td>Rs.{fee.get('fine', 0):,}</td></tr>
                            <tr><td>Total:</td><td><strong>Rs.{fee['total']:,}</strong></td></tr>
                            <tr><td>Paid:</td><td><strong>Rs.{fee['paid']:,}</strong></td></tr>
                            <tr><td>Balance:</td><td>Rs.{fee['balance']:,}</td></tr>
                            <tr><td>Payment Method:</td><td>{fee.get('payment_method', '-')}</td></tr>
                            <tr><td>Transaction No:</td><td>{fee.get('transaction_no', '-')}</td></tr>
                        </table>
                    </div>

                    <div class="receipt-footer">
                        <p>This is a computer-generated receipt and does not require signature.</p>
                        <p>Thank you for your payment!</p>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                col1, col2 = st.columns(2)
                with col1:
                    st.button("🖨️ Print Receipt", use_container_width=True)
                with col2:
                    st.button("⬇️ Download PDF", use_container_width=True)
            else:
                st.error("Receipt not found!")

    with tab4:
        st.subheader("Auto Generate Monthly Fees")
        st.info("This will automatically create fee records for all active students for the current month.")

        if st.button("Generate Fees for Current Month", use_container_width=True, type="primary"):
            current_month = get_current_month()
            students = {k: v for k, v in users.items() if v.get("role") == "Student" and v.get("status") == "Active"}

            count = 0
            for student_id, student in students.items():
                fee_id = generate_id("FEE")
                monthly_fee = student.get("monthly_fee", 5000)
                fees[fee_id] = {
                    "id": fee_id,
                    "student_id": student_id,
                    "student_name": student["name"],
                    "month": current_month,
                    "amount": monthly_fee,
                    "discount": student.get("discount", 0),
                    "fine": 0,
                    "total": monthly_fee - student.get("discount", 0),
                    "paid": 0,
                    "balance": monthly_fee - student.get("discount", 0),
                    "status": "Pending",
                    "due_date": (datetime.now().replace(day=5)).strftime("%Y-%m-%d"),
                    "payment_date": None,
                    "payment_method": None,
                    "receipt_no": None
                }
                count += 1

            save_data("fees", fees)
            st.success(f"Generated fee records for {count} students for {current_month}!")

def render_attendance():
    st.markdown("""
    <div class="dashboard-header">
        <h1>📋 Attendance System</h1>
        <p>Mark and track student attendance records.</p>
    </div>
    """, unsafe_allow_html=True)

    attendance = load_data("attendance")
    users = load_data("users")
    batches = load_data("batches")

    tab1, tab2, tab3 = st.tabs(["✅ Mark Attendance", "📊 View Records", "📈 Reports"])

    with tab1:
        with st.form("mark_attendance_form"):
            st.subheader("Mark Today's Attendance")

            batch_id = st.selectbox("Select Batch", options=list(batches.keys()), 
                                   format_func=lambda x: batches[x]["name"])
            date = st.date_input("Date", value=datetime.now())

            if batch_id:
                batch = batches[batch_id]
                st.write(f"**Batch:** {batch['name']} | **Teacher:** {batch['teacher']}")

                student_list = []
                for student_id in batch.get("students", []):
                    if student_id in users:
                        student_list.append((student_id, users[student_id]["name"]))

                if not student_list:
                    student_list = [(k, v["name"]) for k, v in users.items() if v.get("role") == "Student"]

                st.write("---")
                attendance_data = {}
                for student_id, student_name in student_list:
                    col1, col2 = st.columns([3, 2])
                    with col1:
                        st.write(f"**{student_name}**")
                    with col2:
                        status = st.selectbox(
                            "Status",
                            ["Present", "Absent", "Leave", "Late"],
                            key=f"att_{student_id}"
                        )
                    attendance_data[student_id] = status

            submitted = st.form_submit_button("Save Attendance", use_container_width=True)

            if submitted:
                date_str = str(date)
                if date_str not in attendance:
                    attendance[date_str] = {}

                for student_id, status in attendance_data.items():
                    attendance[date_str][student_id] = {
                        "status": status,
                        "marked_by": st.session_state.user_name,
                        "marked_at": datetime.now().strftime("%H:%M:%S")
                    }

                save_data("attendance", attendance)
                st.success("Attendance saved successfully!")

    with tab2:
        st.subheader("Attendance Records")

        col1, col2 = st.columns(2)
        with col1:
            view_date = st.date_input("Select Date", value=datetime.now(), key="view_date")
        with col2:
            student_filter = st.selectbox("Filter by Student", 
                                        ["All"] + [v["name"] for v in users.values() if v.get("role") == "Student"])

        date_str = str(view_date)
        if date_str in attendance:
            records = attendance[date_str]

            data = []
            for student_id, record in records.items():
                if student_id in users:
                    if student_filter == "All" or users[student_id]["name"] == student_filter:
                        data.append({
                            "Student ID": student_id,
                            "Name": users[student_id]["name"],
                            "Status": record["status"],
                            "Marked By": record.get("marked_by", "-"),
                            "Time": record.get("marked_at", "-")
                        })

            if data:
                df = pd.DataFrame(data)

                def color_status(val):
                    colors = {
                        "Present": "background-color: #dcfce7; color: #166534",
                        "Absent": "background-color: #fee2e2; color: #991b1b",
                        "Leave": "background-color: #fef3c7; color: #92400e",
                        "Late": "background-color: #dbeafe; color: #1e40af"
                    }
                    return colors.get(val, "")

                styled_df = df.style.applymap(color_status, subset=["Status"])
                st.dataframe(styled_df, use_container_width=True, hide_index=True)

                present = sum(1 for d in data if d["Status"] == "Present")
                absent = sum(1 for d in data if d["Status"] == "Absent")
                leave = sum(1 for d in data if d["Status"] == "Leave")
                late = sum(1 for d in data if d["Status"] == "Late")

                col1, col2, col3, col4 = st.columns(4)
                col1.metric("Present", present)
                col2.metric("Absent", absent)
                col3.metric("Leave", leave)
                col4.metric("Late", late)
            else:
                st.info("No records found for the selected criteria.")
        else:
            st.info("No attendance records for this date.")

    with tab3:
        st.subheader("Monthly Attendance Report")

        selected_student = st.selectbox("Select Student", 
                                       [v["name"] for v in users.values() if v.get("role") == "Student"],
                                       key="att_report_student")

        if selected_student:
            student_id = next(k for k, v in users.items() if v["name"] == selected_student and v.get("role") == "Student")

            present_count = 0
            absent_count = 0
            total_days = 0

            for date, records in attendance.items():
                if student_id in records:
                    total_days += 1
                    if records[student_id]["status"] == "Present":
                        present_count += 1
                    elif records[student_id]["status"] == "Absent":
                        absent_count += 1

            if total_days > 0:
                attendance_pct = (present_count / total_days) * 100

                col1, col2, col3 = st.columns(3)
                col1.metric("Total Days", total_days)
                col2.metric("Present", present_count)
                col3.metric("Attendance %", f"{attendance_pct:.1f}%")

                fig = go.Figure(data=[go.Pie(
                    labels=["Present", "Absent", "Leave/Late"],
                    values=[present_count, absent_count, total_days - present_count - absent_count],
                    hole=0.4,
                    marker_colors=["#11998e", "#eb3349", "#f7b733"]
                )])
                fig.update_layout(showlegend=True, margin=dict(l=20, r=20, t=20, b=20))
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No attendance data available for this student.")

def render_homework():
    st.markdown("""
    <div class="dashboard-header">
        <h1>📝 Homework Module</h1>
        <p>Upload and manage homework assignments for students.</p>
    </div>
    """, unsafe_allow_html=True)

    homework = load_data("homework")
    users = load_data("users")

    tab1, tab2 = st.tabs(["📋 All Homework", "➕ Add Homework"])

    with tab1:
        if homework:
            df = pd.DataFrame([
                {
                    "Title": v["title"],
                    "Subject": v["subject"],
                    "Teacher": v["teacher"],
                    "Batch": v.get("batch", "-"),
                    "Due Date": v["due_date"],
                    "Status": v.get("status", "Active")
                }
                for v in homework.values()
            ])
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("No homework assignments found.")

    with tab2:
        with st.form("add_homework_form"):
            st.subheader("Add New Homework")

            col1, col2 = st.columns(2)
            with col1:
                title = st.text_input("Title *")
                subject = st.selectbox("Subject", ["Mathematics", "Physics", "Chemistry", "Biology", "English", "Computer Science"])
                batch = st.selectbox("Batch", ["Morning Batch", "Evening Batch", "Weekend Batch"])

            with col2:
                due_date = st.date_input("Due Date")
                description = st.text_area("Description")
                uploaded_file = st.file_uploader("Upload File (PDF, Word, Image)", 
                                               type=["pdf", "doc", "docx", "jpg", "png"])

            submitted = st.form_submit_button("Add Homework", use_container_width=True)

            if submitted:
                if title:
                    hw_id = generate_id("HW")
                    homework[hw_id] = {
                        "id": hw_id,
                        "title": title,
                        "subject": subject,
                        "teacher": st.session_state.user_name,
                        "batch": batch,
                        "description": description,
                        "due_date": str(due_date),
                        "status": "Active",
                        "created_at": get_current_date(),
                        "file": uploaded_file.name if uploaded_file else None
                    }
                    save_data("homework", homework)
                    st.success(f"Homework '{title}' added successfully!")
                else:
                    st.error("Please enter a title!")

def render_results():
    st.markdown("""
    <div class="dashboard-header">
        <h1>📊 Examination Results</h1>
        <p>Manage and publish exam results for students.</p>
    </div>
    """, unsafe_allow_html=True)

    results = load_data("results")
    users = load_data("users")

    tab1, tab2 = st.tabs(["📋 All Results", "➕ Add Result"])

    with tab1:
        if results:
            df = pd.DataFrame([
                {
                    "Student": v["student_name"],
                    "Exam": v["exam_type"],
                    "Subject": v["subject"],
                    "Obtained": v["obtained_marks"],
                    "Total": v["total_marks"],
                    "Percentage": f"{v['percentage']}%",
                    "Grade": v["grade"],
                    "Remarks": v.get("remarks", "-")
                }
                for v in results.values()
            ])
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("No results found.")

    with tab2:
        with st.form("add_result_form"):
            st.subheader("Add Exam Result")

            students = {k: v["name"] for k, v in users.items() if v.get("role") == "Student"}
            student_id = st.selectbox("Student", options=list(students.keys()), format_func=lambda x: students[x])

            col1, col2 = st.columns(2)
            with col1:
                exam_type = st.selectbox("Exam Type", ["Quiz", "Assignment", "Monthly Test", "Midterm", "Final Exam"])
                subject = st.selectbox("Subject", ["Mathematics", "Physics", "Chemistry", "Biology", "English", "Computer Science"])
                obtained = st.number_input("Obtained Marks", min_value=0, max_value=100, value=0)

            with col2:
                total = st.number_input("Total Marks", min_value=1, max_value=100, value=100)
                date = st.date_input("Exam Date")
                remarks = st.text_input("Remarks")

            submitted = st.form_submit_button("Add Result", use_container_width=True)

            if submitted:
                percentage = (obtained / total) * 100

                if percentage >= 90:
                    grade = "A+"
                elif percentage >= 80:
                    grade = "A"
                elif percentage >= 70:
                    grade = "B+"
                elif percentage >= 60:
                    grade = "B"
                elif percentage >= 50:
                    grade = "C"
                else:
                    grade = "F"

                res_id = generate_id("RES")
                results[res_id] = {
                    "id": res_id,
                    "student_id": student_id,
                    "student_name": students[student_id],
                    "exam_type": exam_type,
                    "subject": subject,
                    "obtained_marks": obtained,
                    "total_marks": total,
                    "percentage": round(percentage, 2),
                    "grade": grade,
                    "remarks": remarks,
                    "date": str(date)
                }
                save_data("results", results)
                st.success(f"Result added! Grade: {grade} ({percentage:.1f}%)")

def render_notifications():
    st.markdown("""
    <div class="dashboard-header">
        <h1>📢 Notification System</h1>
        <p>Send and manage notifications for all users.</p>
    </div>
    """, unsafe_allow_html=True)

    notifications = load_data("notifications")

    tab1, tab2 = st.tabs(["📋 All Notifications", "➕ Send Notification"])

    with tab1:
        if notifications:
            df = pd.DataFrame([
                {
                    "Title": v["title"],
                    "Type": v["type"],
                    "Message": v["message"][:50] + "..." if len(v["message"]) > 50 else v["message"],
                    "Target": v["target"],
                    "Date": v["date"],
                    "Status": "Read" if v.get("read") else "Unread"
                }
                for v in notifications.values()
            ])
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("No notifications found.")

    with tab2:
        with st.form("send_notification_form"):
            st.subheader("Send New Notification")

            title = st.text_input("Title *")
            message = st.text_area("Message *")

            col1, col2 = st.columns(2)
            with col1:
                notif_type = st.selectbox("Type", ["Fee Reminder", "Holiday", "Exam Schedule", 
                                                   "Result Announcement", "Emergency Notice", "General Announcement"])
            with col2:
                target = st.selectbox("Target", ["All", "Students", "Parents", "Teachers", "Specific User"])

            if target == "Specific User":
                users = load_data("users")
                target_user = st.selectbox("Select User", options=list(users.keys()), 
                                         format_func=lambda x: f"{users[x]['name']} ({users[x]['role']})")
            else:
                target_user = target.lower()

            submitted = st.form_submit_button("Send Notification", use_container_width=True)

            if submitted:
                if title and message:
                    notif_id = generate_id("NOTIF")
                    notifications[notif_id] = {
                        "id": notif_id,
                        "title": title,
                        "message": message,
                        "type": notif_type,
                        "target": target_user,
                        "date": get_current_date(),
                        "read": False
                    }
                    save_data("notifications", notifications)
                    st.success("Notification sent successfully!")
                else:
                    st.error("Please fill in all required fields!")

def render_reports():
    st.markdown("""
    <div class="dashboard-header">
        <h1>📈 Reports & Analytics</h1>
        <p>Generate comprehensive reports for your institute.</p>
    </div>
    """, unsafe_allow_html=True)

    report_type = st.selectbox("Select Report Type", [
        "Student Report",
        "Attendance Report",
        "Fee Collection Report",
        "Pending Fee Report",
        "Teacher Report",
        "Monthly Income Report",
        "Yearly Income Report",
        "Exam Report"
    ])

    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("Start Date", value=datetime.now() - timedelta(days=30))
    with col2:
        end_date = st.date_input("End Date", value=datetime.now())

    if st.button("Generate Report", use_container_width=True, type="primary"):
        st.success(f"{report_type} generated successfully!")

        if report_type == "Student Report":
            users = load_data("users")
            students = {k: v for k, v in users.items() if v.get("role") == "Student"}
            df = pd.DataFrame([
                {"ID": k, "Name": v["name"], "Class": v.get("class", "-"), 
                 "Batch": v.get("batch", "-"), "Status": v.get("status", "Active")}
                for k, v in students.items()
            ])
            st.dataframe(df, use_container_width=True, hide_index=True)

        elif report_type == "Fee Collection Report":
            fees = load_data("fees")
            df = pd.DataFrame([
                {"Receipt No": v.get("receipt_no", "-"), "Student": v["student_name"], 
                 "Month": v["month"], "Amount": v["paid"], "Date": v.get("payment_date", "-")}
                for v in fees.values() if v["status"] == "Paid"
            ])
            st.dataframe(df, use_container_width=True, hide_index=True)

            if not df.empty:
                fig = px.bar(df, x="Student", y="Amount", title="Fee Collection by Student")
                st.plotly_chart(fig, use_container_width=True)

        elif report_type == "Pending Fee Report":
            fees = load_data("fees")
            df = pd.DataFrame([
                {"Student": v["student_name"], "Month": v["month"], 
                 "Amount Due": v["balance"], "Due Date": v["due_date"]}
                for v in fees.values() if v["status"] == "Pending"
            ])
            st.dataframe(df, use_container_width=True, hide_index=True)

        col1, col2 = st.columns(2)
        with col1:
            st.button("📄 Export as PDF", use_container_width=True)
        with col2:
            st.button("📊 Export as Excel", use_container_width=True)

def render_settings():
    st.markdown("""
    <div class="dashboard-header">
        <h1>⚙️ Institute Settings</h1>
        <p>Configure your institute details and preferences.</p>
    </div>
    """, unsafe_allow_html=True)

    settings = load_data("settings")

    with st.form("settings_form"):
        st.subheader("General Settings")

        col1, col2 = st.columns(2)
        with col1:
            institute_name = st.text_input("Institute Name", value=settings.get("institute_name", ""))
            address = st.text_area("Address", value=settings.get("address", ""))
            phone = st.text_input("Phone", value=settings.get("phone", ""))
            email = st.text_input("Email", value=settings.get("email", ""))

        with col2:
            website = st.text_input("Website", value=settings.get("website", ""))
            bank_details = st.text_area("Bank Details", value=settings.get("bank_details", ""))
            fee_due_date = st.number_input("Fee Due Date (Day of Month)", min_value=1, max_value=31, 
                                          value=settings.get("fee_due_date", 5))
            receipt_prefix = st.text_input("Receipt Prefix", value=settings.get("receipt_prefix", "RCP"))

        col3, col4 = st.columns(2)
        with col3:
            currency = st.selectbox("Currency", ["PKR", "USD", "EUR", "GBP"], 
                                   index=["PKR", "USD", "EUR", "GBP"].index(settings.get("currency", "PKR")))
        with col4:
            timezone = st.selectbox("Timezone", ["Asia/Karachi", "Asia/Dubai", "Asia/Kolkata", "UTC"],
                                   index=0 if settings.get("timezone") == "Asia/Karachi" else 0)

        submitted = st.form_submit_button("Save Settings", use_container_width=True)

        if submitted:
            settings.update({
                "institute_name": institute_name,
                "address": address,
                "phone": phone,
                "email": email,
                "website": website,
                "bank_details": bank_details,
                "fee_due_date": fee_due_date,
                "receipt_prefix": receipt_prefix,
                "currency": currency,
                "timezone": timezone
            })
            save_data("settings", settings)
            st.success("Settings saved successfully!")

def render_profile():
    st.markdown("""
    <div class="dashboard-header">
        <h1>👤 My Profile</h1>
        <p>Manage your account settings and preferences.</p>
    </div>
    """, unsafe_allow_html=True)

    users = load_data("users")
    user = users.get(st.session_state.user_id, {})

    col1, col2 = st.columns([1, 2])

    with col1:
        st.markdown(f"""
        <div class="profile-card">
            <div class="profile-avatar">{user.get('name', 'U')[0]}</div>
            <h3>{user.get('name', 'User')}</h3>
            <p style="color: #64748b;">{st.session_state.user_role}</p>
            <p style="color: #94a3b8; font-size: 14px;">{st.session_state.user_id}</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        tab1, tab2 = st.tabs(["Edit Profile", "Change Password"])

        with tab1:
            with st.form("edit_profile_form"):
                name = st.text_input("Full Name", value=user.get("name", ""))
                email = st.text_input("Email", value=user.get("email", ""))
                phone = st.text_input("Phone", value=user.get("phone", ""))

                if user.get("role") == "Student":
                    address = st.text_area("Address", value=user.get("address", ""))

                submitted = st.form_submit_button("Update Profile", use_container_width=True)

                if submitted:
                    users[st.session_state.user_id]["name"] = name
                    users[st.session_state.user_id]["email"] = email
                    users[st.session_state.user_id]["phone"] = phone
                    if user.get("role") == "Student":
                        users[st.session_state.user_id]["address"] = address
                    save_data("users", users)
                    st.session_state.user_name = name
                    st.success("Profile updated successfully!")

        with tab2:
            with st.form("change_password_form"):
                current = st.text_input("Current Password", type="password")
                new_pass = st.text_input("New Password", type="password")
                confirm = st.text_input("Confirm New Password", type="password")

                submitted = st.form_submit_button("Change Password", use_container_width=True)

                if submitted:
                    if current and new_pass and confirm:
                        if users[st.session_state.user_id]["password"] == hash_password(current):
                            if new_pass == confirm:
                                users[st.session_state.user_id]["password"] = hash_password(new_pass)
                                save_data("users", users)
                                st.success("Password changed successfully!")
                            else:
                                st.error("New passwords do not match!")
                        else:
                            st.error("Current password is incorrect!")
                    else:
                        st.error("Please fill in all fields!")

# Student-specific pages
def render_my_attendance():
    st.markdown("""
    <div class="dashboard-header">
        <h1>📋 My Attendance</h1>
        <p>View your attendance records and statistics.</p>
    </div>
    """, unsafe_allow_html=True)

    attendance = load_data("attendance")
    student_id = st.session_state.user_id

    present_count = 0
    absent_count = 0
    total_days = 0

    for date, records in attendance.items():
        if student_id in records:
            total_days += 1
            if records[student_id]["status"] == "Present":
                present_count += 1
            elif records[student_id]["status"] == "Absent":
                absent_count += 1

    if total_days > 0:
        attendance_pct = (present_count / total_days) * 100

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Days", total_days)
        col2.metric("Present", present_count)
        col3.metric("Absent", absent_count)
        col4.metric("Percentage", f"{attendance_pct:.1f}%")

        data = []
        for date, records in sorted(attendance.items()):
            if student_id in records:
                data.append({
                    "Date": date,
                    "Status": records[student_id]["status"],
                    "Marked By": records[student_id].get("marked_by", "-")
                })

        df = pd.DataFrame(data)
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("No attendance records found.")

def render_my_fees():
    st.markdown("""
    <div class="dashboard-header">
        <h1>💰 My Fee Status</h1>
        <p>View your fee records and payment history.</p>
    </div>
    """, unsafe_allow_html=True)

    fees = load_data("fees")
    student_id = st.session_state.user_id

    student_fees = {k: v for k, v in fees.items() if v["student_id"] == student_id}

    if student_fees:
        total_paid = sum(f["paid"] for f in student_fees.values())
        total_pending = sum(f["balance"] for f in student_fees.values() if f["status"] == "Pending")
        total_amount = sum(f["total"] for f in student_fees.values())

        col1, col2, col3 = st.columns(3)
        col1.metric("Total Fees", f"Rs.{total_amount:,}")
        col2.metric("Paid", f"Rs.{total_paid:,}")
        col3.metric("Pending", f"Rs.{total_pending:,}")

        df = pd.DataFrame([
            {
                "Month": v["month"],
                "Amount": f"Rs.{v['amount']:,}",
                "Discount": f"Rs.{v.get('discount', 0):,}",
                "Total": f"Rs.{v['total']:,}",
                "Paid": f"Rs.{v['paid']:,}",
                "Balance": f"Rs.{v['balance']:,}",
                "Status": v["status"],
                "Due Date": v["due_date"]
            }
            for v in student_fees.values()
        ])
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("No fee records found.")

def render_my_homework():
    st.markdown("""
    <div class="dashboard-header">
        <h1>📝 My Homework</h1>
        <p>View and download your homework assignments.</p>
    </div>
    """, unsafe_allow_html=True)

    homework = load_data("homework")
    users = load_data("users")
    student = users.get(st.session_state.user_id, {})
    student_batch = student.get("batch", "")

    my_homework = {k: v for k, v in homework.items() if v.get("batch") == student_batch or v.get("batch") == "All"}

    if my_homework:
        for hw_id, hw in my_homework.items():
            with st.container():
                st.markdown(f"""
                <div style="background: white; border-radius: 12px; padding: 20px; margin-bottom: 15px; 
                           box-shadow: 0 2px 4px rgba(0,0,0,0.05); border-left: 4px solid #667eea;">
                    <h4 style="margin: 0 0 10px 0; color: #1e293b;">{hw['title']}</h4>
                    <p style="margin: 0; color: #64748b; font-size: 14px;">
                        <strong>Subject:</strong> {hw['subject']} | 
                        <strong>Teacher:</strong> {hw['teacher']} | 
                        <strong>Due:</strong> {hw['due_date']}
                    </p>
                    <p style="margin: 10px 0 0 0; color: #475569;">{hw.get('description', 'No description')}</p>
                </div>
                """, unsafe_allow_html=True)

                col1, col2 = st.columns([1, 4])
                with col1:
                    if hw.get("file"):
                        st.button(f"⬇️ Download", key=f"dl_{hw_id}")
                st.markdown("<br>", unsafe_allow_html=True)
    else:
        st.info("No homework assignments found for your batch.")

def render_my_results():
    st.markdown("""
    <div class="dashboard-header">
        <h1>📊 My Results</h1>
        <p>View your exam results and performance.</p>
    </div>
    """, unsafe_allow_html=True)

    results = load_data("results")
    student_id = st.session_state.user_id

    student_results = {k: v for k, v in results.items() if v["student_id"] == student_id}

    if student_results:
        df = pd.DataFrame([
            {
                "Exam": v["exam_type"],
                "Subject": v["subject"],
                "Obtained": v["obtained_marks"],
                "Total": v["total_marks"],
                "Percentage": f"{v['percentage']}%",
                "Grade": v["grade"],
                "Remarks": v.get("remarks", "-")
            }
            for v in student_results.values()
        ])
        st.dataframe(df, use_container_width=True, hide_index=True)

        fig = px.bar(df, x="Subject", y="Percentage", color="Grade",
                    title="Performance by Subject",
                    color_discrete_map={"A+": "#11998e", "A": "#38ef7d", "B+": "#667eea", 
                                       "B": "#764ba2", "C": "#f7b733", "F": "#eb3349"})
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No results found.")

# Parent-specific pages
def render_my_children():
    st.markdown("""
    <div class="dashboard-header">
        <h1>👨‍👩‍👧 My Children</h1>
        <p>View your children's academic information.</p>
    </div>
    """, unsafe_allow_html=True)

    users = load_data("users")
    parent = users.get(st.session_state.user_id, {})
    children_ids = parent.get("children", [])

    for child_id in children_ids:
        if child_id in users:
            child = users[child_id]
            with st.container():
                st.markdown(f"""
                <div style="background: white; border-radius: 16px; padding: 25px; margin-bottom: 20px; 
                           box-shadow: 0 4px 6px rgba(0,0,0,0.05);">
                    <div style="display: flex; align-items: center; gap: 20px;">
                        <div style="width: 80px; height: 80px; border-radius: 50%; 
                                   background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                                   display: flex; align-items: center; justify-content: center;
                                   color: white; font-size: 32px; font-weight: 700;">
                            {child['name'][0]}
                        </div>
                        <div>
                            <h3 style="margin: 0; color: #1e293b;">{child['name']}</h3>
                            <p style="margin: 5px 0 0 0; color: #64748b;">
                                {child.get('class', '-')} | {child.get('batch', '-')} | 
                                Status: <span class="status-active">{child.get('status', 'Active')}</span>
                            </p>
                        </div>
                    </div>
                    <div style="margin-top: 20px; display: grid; grid-template-columns: 1fr 1fr; gap: 15px;">
                        <div>
                            <p style="margin: 0; color: #94a3b8; font-size: 12px;">PHONE</p>
                            <p style="margin: 5px 0 0 0; color: #1e293b; font-weight: 600;">{child.get('phone', '-')}</p>
                        </div>
                        <div>
                            <p style="margin: 0; color: #94a3b8; font-size: 12px;">EMAIL</p>
                            <p style="margin: 5px 0 0 0; color: #1e293b; font-weight: 600;">{child.get('email', '-')}</p>
                        </div>
                        <div>
                            <p style="margin: 0; color: #94a3b8; font-size: 12px;">MONTHLY FEE</p>
                            <p style="margin: 5px 0 0 0; color: #1e293b; font-weight: 600;">Rs.{child.get('monthly_fee', 0):,}</p>
                        </div>
                        <div>
                            <p style="margin: 0; color: #94a3b8; font-size: 12px;">SUBJECTS</p>
                            <p style="margin: 5px 0 0 0; color: #1e293b; font-weight: 600;">{', '.join(child.get('subjects', []))}</p>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    if st.button(f"📋 Attendance", key=f"att_{child_id}"):
                        st.session_state.selected_child = child_id
                        set_page('child_attendance')
                with col2:
                    if st.button(f"💰 Fees", key=f"fee_{child_id}"):
                        st.session_state.selected_child = child_id
                        set_page('child_fees')
                with col3:
                    if st.button(f"📝 Homework", key=f"hw_{child_id}"):
                        st.session_state.selected_child = child_id
                        set_page('child_homework')
                with col4:
                    if st.button(f"📊 Results", key=f"res_{child_id}"):
                        st.session_state.selected_child = child_id
                        set_page('child_results')

def render_parent_fees():
    st.markdown("""
    <div class="dashboard-header">
        <h1>💰 Fee Status</h1>
        <p>View fee status for all your children.</p>
    </div>
    """, unsafe_allow_html=True)

    users = load_data("users")
    fees = load_data("fees")
    parent = users.get(st.session_state.user_id, {})
    children_ids = parent.get("children", [])

    for child_id in children_ids:
        if child_id in users:
            child = users[child_id]
            child_fees = {k: v for k, v in fees.items() if v["student_id"] == child_id}

            st.subheader(f"{child['name']}")

            if child_fees:
                total_pending = sum(f["balance"] for f in child_fees.values() if f["status"] == "Pending")
                total_paid = sum(f["paid"] for f in child_fees.values())

                col1, col2 = st.columns(2)
                col1.metric("Total Paid", f"Rs.{total_paid:,}")
                col2.metric("Pending Amount", f"Rs.{total_pending:,}")

                df = pd.DataFrame([
                    {"Month": v["month"], "Amount": f"Rs.{v['total']:,}", 
                     "Paid": f"Rs.{v['paid']:,}", "Balance": f"Rs.{v['balance']:,}", 
                     "Status": v["status"]}
                    for v in child_fees.values()
                ])
                st.dataframe(df, use_container_width=True, hide_index=True)
            else:
                st.info("No fee records found.")

            st.markdown("<hr>", unsafe_allow_html=True)

# Teacher-specific pages
def render_teacher_dashboard():
    st.markdown("""
    <div class="dashboard-header">
        <h1>👨‍🏫 Teacher Dashboard</h1>
        <p>Manage your classes, attendance, and assignments.</p>
    </div>
    """, unsafe_allow_html=True)

    users = load_data("users")
    batches = load_data("batches")
    homework = load_data("homework")

    # Today's classes
    st.markdown('<div class="section-title">📚 Today Classes</div>', unsafe_allow_html=True)

    teacher_batches = {k: v for k, v in batches.items() if v.get("teacher") == st.session_state.user_name}

    if teacher_batches:
        for batch_id, batch in teacher_batches.items():
            st.markdown(f"""
            <div style="background: white; border-radius: 12px; padding: 20px; margin-bottom: 15px;
                       box-shadow: 0 2px 4px rgba(0,0,0,0.05); border-left: 4px solid #11998e;">
                <h4 style="margin: 0 0 10px 0;">{batch['name']}</h4>
                <p style="margin: 0; color: #64748b;">
                    <strong>Time:</strong> {batch['timing']} | 
                    <strong>Room:</strong> {batch['room']} | 
                    <strong>Students:</strong> {len(batch.get('students', []))}/{batch['capacity']}
                </p>
                <p style="margin: 5px 0 0 0; color: #64748b;">
                    <strong>Subjects:</strong> {', '.join(batch.get('subjects', []))}
                </p>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("No batches assigned to you yet.")

    # Quick actions
    st.markdown('<div class="section-title">⚡ Quick Actions</div>', unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        if st.button("📋 Mark Attendance", use_container_width=True):
            set_page('attendance')
    with col2:
        if st.button("📝 Add Homework", use_container_width=True):
            set_page('homework')
    with col3:
        if st.button("📊 Add Results", use_container_width=True):
            set_page('results')
    with col4:
        if st.button("👨‍🎓 Student List", use_container_width=True):
            set_page('students')

    # Recent homework
    st.markdown('<div class="section-title">📝 Recent Homework</div>', unsafe_allow_html=True)

    teacher_hw = {k: v for k, v in homework.items() if v.get("teacher") == st.session_state.user_name}

    if teacher_hw:
        df = pd.DataFrame([
            {"Title": v["title"], "Subject": v["subject"], "Batch": v.get("batch", "-"), "Due Date": v["due_date"]}
            for v in list(teacher_hw.values())[:5]
        ])
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("No homework assignments created yet.")

# Main app logic
def main():
    if not st.session_state.authenticated:
        render_login_page()
    else:
        render_sidebar()

        page = st.session_state.page

        if st.session_state.user_role == "Teacher" and page == 'dashboard':
            render_teacher_dashboard()
        elif page == 'dashboard':
            render_dashboard()
        elif page == 'students':
            render_students()
        elif page == 'teachers':
            render_teachers()
        elif page == 'parents':
            render_parents()
        elif page == 'batches':
            render_batches()
        elif page == 'subjects':
            render_subjects()
        elif page == 'fees':
            render_fees()
        elif page == 'attendance':
            render_attendance()
        elif page == 'homework':
            render_homework()
        elif page == 'results':
            render_results()
        elif page == 'notifications':
            render_notifications()
        elif page == 'reports':
            render_reports()
        elif page == 'settings':
            render_settings()
        elif page == 'profile':
            render_profile()
        elif page == 'my_attendance':
            render_my_attendance()
        elif page == 'my_fees':
            render_my_fees()
        elif page == 'my_homework':
            render_my_homework()
        elif page == 'my_results':
            render_my_results()
        elif page == 'my_children':
            render_my_children()
        elif page == 'parent_fees':
            render_parent_fees()
        else:
            render_dashboard()

if __name__ == "__main__":
    main()
