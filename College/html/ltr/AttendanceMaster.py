#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import sys, os, cgitb,cgi, http.cookies as Cookie
import StudentHeader

# Enable debugging
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')

# -----------------------------
# -----------------------------
# Step 1: Get Student ID from URL
# -----------------------------
form = cgi.FieldStorage()
student_id = form.getvalue("id")

if not student_id:
    print("<h3 style='color:red; text-align:center;'>⚠️ Missing Student ID! Please go back to Dashboard.</h3>")
    sys.exit()


# -----------------------------
# Display Page
# -----------------------------
print(f"""
<div class="container text-center mt-5">
    <h2 class="mb-4 text-white p-3 rounded" style="background:#001d62;">📋 Select Attendance Type</h2>
    <div class="row justify-content-center">
        <div class="col-md-4">
            <div class="card shadow-lg p-4 border-0" 
                 style="cursor:pointer; background:linear-gradient(135deg, #0072ff, #00c6ff); color:white;"
                 onclick="window.location.href='LectureAttendanceList.py?student_id={student_id}'">
                <h3>🎓 Lecture Attendance</h3>
                <p>View your lecture attendance records</p>
            </div>
        </div>
        <div class="col-md-4">
            <div class="card shadow-lg p-4 border-0" 
                 style="cursor:pointer; background:linear-gradient(135deg, #ff512f, #dd2476); color:white;"
                 onclick="window.location.href='PracticalAttendanceList.py?student_id={student_id}'">
                <h3>🧪 Practical Attendance</h3>
                <p>View your practical attendance records</p>
            </div>
        </div>
    </div>
</div>

<div class="text-center mt-4">
    <a href="StudentPanel.py" class="btn btn-secondary px-4">🔙 Back to Dashboard</a>
</div>
""")

import StudentFooter
