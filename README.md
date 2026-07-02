# 🎓 Tuition Management Portal

A complete, modern Tuition Management System built with Streamlit. Manage students, teachers, parents, fees, attendance, homework, results, and more — all from one beautiful dashboard.

## 🚀 Quick Start

### Local Development
```bash
pip install -r requirements.txt
streamlit run app.py
```

### Streamlit Cloud Deployment
1. Push this folder to a GitHub repository
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repo
4. Set **Main file path** to `app.py`
5. Click **Deploy**

## 🔑 Demo Credentials

| Role     | Username   | Password     |
|----------|------------|--------------|
| Admin    | `admin`    | `admin123`   |
| Teacher  | `teacher1` | `teacher123` |
| Student  | `student1` | `student123` |
| Parent   | `parent1`  | `parent123`  |

## ✨ Features

### 👨‍💼 Admin
- Dashboard with analytics cards & charts
- Student Management (CRUD + Search)
- Teacher Management
- Parent Management
- Batch & Subject Management
- Fee Management with auto-generation
- Attendance System
- Homework Module
- Examination Results
- Notification System
- Reports (PDF/Excel export ready)
- Institute Settings

### 👨‍🏫 Teacher
- Today's Classes overview
- Mark Attendance
- Upload Homework
- Enter Exam Results
- View Student Lists

### 👨‍🎓 Student
- View My Attendance
- Check Fee Status
- Download Homework
- View Exam Results

### 👨‍👩‍👧 Parent
- View Children's Profiles
- Check Fee Status
- View Attendance & Results

## 📁 File Structure
```
tuition_management_portal/
├── app.py              # Main application
├── requirements.txt    # Python dependencies
├── data/               # JSON data storage (auto-created)
│   ├── users.json
│   ├── batches.json
│   ├── subjects.json
│   ├── fees.json
│   ├── attendance.json
│   ├── homework.json
│   ├── results.json
│   ├── notifications.json
│   ├── settings.json
│   └── logs.json
└── README.md
```

## 🛡️ Security
- SHA-256 password hashing
- Role-based access control
- Session management
- Input validation

## 📝 Notes
- Data is stored in JSON files (no database needed)
- All data persists between sessions
- Demo data auto-generates on first run
- Fully responsive design
