#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import sys
import cgi
import cgitb
cgitb.enable()

sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

print("""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>🎓 Student Panel</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
<style>
    body { font-family: 'Poppins', sans-serif; background: #f4f6fc; margin: 0; }

    /* Sidebar */
    .sidebar {
        position: fixed;
        top: 0; left: 0;
        width: 250px;
        height: 100%;
        background-color: #001d62;
        padding-top: 20px;
        box-shadow: 2px 0 12px rgba(0,0,0,0.2);
        color: #fff;
    }
    .profile {
        text-align: center;
        margin-bottom: 30px;
    }
    .profile img {
        width: 80px; height: 80px;
        border-radius: 50%;
        border: 2px solid #fff;
        margin-bottom: 10px;
    }
    .profile h5 { margin: 0; font-weight: 600; }
    .nav-link {
        color: #fff;
        padding: 12px 20px;
        display: block;
        border-radius: 10px;
        margin: 5px 10px;
        transition: 0.3s;
        cursor: pointer;
    }
    .nav-link:hover, .nav-link.active {
        background-color: #1636a0;
        color: #fff;
        transform: translateX(5px);
    }

    /* Main content */
    .main-content {
        margin-left: 270px;
        padding: 30px;
    }

    .content-section {
        display: none;
        background: #fff;
        padding: 30px;
        border-radius: 15px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        margin-bottom: 30px;
    }

    h3 { color: #001d62; font-weight: 600; border-bottom: 3px solid #001d62; display: inline-block; padding-bottom: 5px; }
    label { font-weight: 500; color: #001d62; }
    .btn-primary { background-color: #001d62; border: none; transition: 0.3s; }
    .btn-primary:hover { background-color: #0033aa; }
    th { background-color: #001d62; color: #fff; text-align: center; }
    td { text-align: center; }
    footer { margin-top: 60px; background-color: #001d62; color: #fff; text-align: center; padding: 10px; border-radius: 0 0 10px 10px; }

    @media (max-width: 768px) {
        .sidebar { width: 100%; height: auto; position: relative; }
        .main-content { margin-left: 0; }
    }
</style>
</head>
<body>

<div class="sidebar">
    <div class="profile">
        <img src="student_photo.jpg" alt="Profile">
        <h5>Shraddha Thorat</h5>
        <small>1st Year MCA</small>
    </div>
    <div class="nav flex-column">
        <div class="nav-link active" id="marksCard">🧾 Marks List</div>
        <div class="nav-link" id="attendanceCard">📋 Attendance Master</div>
        <div class="nav-link" id="syllabusCard">📘 Syllabus</div>
        <div class="nav-link" id="assignmentCard">📝 Assignment</div>
        <div class="nav-link" id="timetableCard">🕒 Exam Time Table</div>
        <div class="nav-link" id="subjectCard">📚 Subjects</div>
    </div>
</div>

<div class="main-content">
    <!-- Marks Section -->
    <div id="marksSection" class="content-section">
        <h3>Marks List</h3>
        <form class="row g-3 mt-3">
            <div class="col-md-4"><label>Select Semester</label><select class="form-select"><option>1st Semester</option><option>2nd Semester</option><option>3rd Semester</option></select></div>
            <div class="col-md-4"><label>Select Subject</label><select class="form-select"><option>Mathematics</option><option>Data Structures</option><option>DBMS</option></select></div>
            <div class="col-md-4"><label>Exam Type</label><select class="form-select"><option>Internal</option><option>Final</option></select></div>
            <div class="col-md-3"><label>Exam Date</label><input type="date" class="form-control"></div>
            <div class="col-md-3"><label>Total Marks</label><input type="number" class="form-control" placeholder="100"></div>
            <div class="col-md-3"><label>Marks Obtained</label><input type="number" class="form-control" placeholder="85"></div>
            <div class="col-md-3"><label>Status</label><input type="text" class="form-control" value="Pass" readonly></div>
            <div class="col-12 text-center mt-4"><button type="submit" class="btn btn-primary px-4">View Marks</button></div>
        </form>
    </div>

    <!-- Attendance Section -->
    <div id="attendanceSection" class="content-section">
        <h3>Attendance Master</h3>
        <form class="row g-3 mt-3">
            <div class="col-md-4"><label>Subject Name</label><select class="form-select"><option>Data Structures</option><option>Python Lab</option></select></div>
            <div class="col-md-4"><label>Attendance Type</label><select class="form-select"><option>Lecture</option><option>Practical</option></select></div>
            <div class="col-md-4"><label>Date Range</label><input type="text" class="form-control" placeholder="01-Apr-2025 to 15-Apr-2025"></div>
            <div class="col-12 text-center mt-4"><button type="submit" class="btn btn-primary px-4">View Attendance</button></div>
        </form>
        <table class="table table-bordered mt-4">
            <thead><tr><th>Date</th><th>Subject</th><th>Type</th><th>Status</th></tr></thead>
            <tbody><tr><td>10-Apr-2025</td><td>Data Structures</td><td>Lecture</td><td>Present</td></tr>
                   <tr><td>11-Apr-2025</td><td>Data Structures</td><td>Lecture</td><td>Absent</td></tr></tbody>
        </table>
    </div>

    <!-- Syllabus Section -->
    <div id="syllabusSection" class="content-section">
        <h3>Syllabus</h3>
        <ul>
            <li>Data Structures – Stack, Queue, Tree</li>
            <li>DBMS – ER Model, Normalization</li>
            <li>Operating Systems – Scheduling, Deadlocks</li>
        </ul>
    </div>

    <!-- Assignment Section -->
    <div id="assignmentSection" class="content-section">
        <h3>Assignments</h3>
        <ul>
            <li>Java Project Report – Due: 20 Oct</li>
            <li>SQL Mini Task – Due: 25 Oct</li>
        </ul>
    </div>

    <!-- Exam Time Table -->
    <div id="timetableSection" class="content-section">
        <h3>Exam Time Table</h3>
        <table class="table table-bordered mt-3">
            <thead><tr><th>Subject</th><th>Date</th><th>Time</th></tr></thead>
            <tbody>
                <tr><td>DBMS</td><td>10 Nov</td><td>10:00 AM</td></tr>
                <tr><td>Java</td><td>12 Nov</td><td>2:00 PM</td></tr>
            </tbody>
        </table>
    </div>

    <!-- Subject Section -->
    <div id="subjectSection" class="content-section">
        <h3>Subjects</h3>
        <ul>
            <li>Data Structures</li>
            <li>Web Technology</li>
            <li>Operating Systems</li>
            <li>DBMS</li>
        </ul>
    </div>
</div>

<footer>© 2025 Student Portal | Developed by Shraddha D. Thorat</footer>

<script>
const sections = ['marks','attendance','syllabus','assignment','timetable','subject'];
sections.forEach(name => {
    const card = document.getElementById(name+'Card');
    card.addEventListener('click', () => {
        sections.forEach(n => document.getElementById(n+'Section').style.display='none');
        document.querySelectorAll('.nav-link').forEach(e => e.classList.remove('active'));
        card.classList.add('active');
        document.getElementById(name+'Section').style.display='block';
    });
});
// Show Marks section by default
document.getElementById('marksSection').style.display='block';
</script>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
""")
