#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import sys, cgi, cgitb, os, mysql.connector, http.cookies as Cookie
import StudentHeader

# Enable debugging
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')

# -----------------------------
# Step 1: Get Student ID from URL
# -----------------------------
form = cgi.FieldStorage()
student_id = form.getvalue("id") or form.getvalue("student_id")

if not student_id:
    print("<h3 style='color:red; text-align:center;'>⚠️ Missing Student ID! Please go back to Dashboard.</h3>")
    sys.exit()

# -----------------------------
# Step 2: Connect to the database
# -----------------------------
try:
    db = mysql.connector.connect(
        host="localhost",
        user="",
        password="",
        database="college",
        ssl_disabled=True,
        use_pure=True
    )
    cur = db.cursor(dictionary=True)

    # Fetch student details
    cur.execute("""
        SELECT CONCAT(FirstName, ' ', MiddleName, ' ', LastName) AS fullname,
               SelectDepartmentName, SelectYear, SelectDivision, RolINo
        FROM studentadd
        WHERE id = %s
    """, (student_id,))
    student = cur.fetchone()

    if not student:
        print("<h3 class='text-danger text-center mt-4'>⚠️ Student not found!</h3>")
        sys.exit()

    student_name = student["fullname"]
    dept = student["SelectDepartmentName"]
    year = student["SelectYear"]
    div_num = str(student["SelectDivision"])
    rollno = str(student["RolINo"])

    # ✅ Convert division number → letter
    div_map = {"1": "A", "2": "B", "3": "C"}
    division = div_map.get(div_num, "A")

    # ✅ Fetch lecture attendance
    cur.execute("""
        SELECT Subject, AttendanceDate, AbsentRollNo, CreatedAt
        FROM studentlectureattendance
        WHERE Department=%s AND Year=%s AND Division=%s
        ORDER BY AttendanceDate DESC
    """, (dept, year, division))
    attendance = cur.fetchall()

except Exception as e:
    print(f"<h3 style='color:red;'>Database connection error: {e}</h3>")
    sys.exit()

# -----------------------------
# Step 3: Responsive HTML layout
# -----------------------------
print("""
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body {
    background-color: #f5f7fa;
    font-family: 'Segoe UI', sans-serif;
    margin: 0;
    padding: 0;
}
.container {
    max-width: 1000px;
    margin: 20px auto;
    padding: 15px;
}
.card {
    border-radius: 12px;
    background: #fff;
    box-shadow: 0 4px 12px rgba(0,0,0,0.1);
}
.card-header {
    border-top-left-radius: 12px;
    border-top-right-radius: 12px;
    padding: 15px;
}
.table {
    width: 100%;
    border-collapse: collapse;
}
.table th, .table td {
    padding: 10px;
    text-align: center;
    border: 1px solid #ddd;
    font-size: 15px;
}
.table th {
    background-color: #0d6efd;
    color: #fff;
}
.table-striped tbody tr:nth-child(odd) {
    background-color: #f9f9f9;
}
.btn {
    display: inline-block;
    padding: 10px 18px;
    background-color: #6c757d;
    color: white;
    text-decoration: none;
    border-radius: 6px;
}
.btn:hover {
    background-color: #5a6268;
}
@media (max-width: 768px) {
    .table th, .table td {
        font-size: 13px;
        padding: 8px;
    }
    h3 {
        font-size: 20px;
    }
    h5 {
        font-size: 15px;
    }
}
@media (max-width: 480px) {
    .container {
        padding: 10px;
    }
    .table {
        display: block;
        overflow-x: auto;
        white-space: nowrap;
    }
    .btn {
        display: block;
        width: 100%;
        text-align: center;
        margin-top: 10px;
    }
}
</style>
""")

# -----------------------------
# Step 4: Display Data
# -----------------------------
print("""
<div class="container">
  <div class="card">
    <div class="card-header bg-primary text-white text-center">
      <h3>📘 Lecture Attendance</h3>
    </div>
    <div class="card-body">
""")

if attendance:
    print(f"""
      <h5 class='text-center text-muted mb-3'>
        {student_name} | {dept}, {year}, Div {division}
      </h5>
      <div class="table-responsive">
        <table class="table table-striped table-bordered">
          <thead>
            <tr>
              <th>Sr No</th>
              <th>Subject</th>
              <th>Date</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody>
    """)
    sr = 1
    for record in attendance:
        absent_list = str(record['AbsentRollNo']).split(',')
        status = ("<span class='text-danger fw-bold'>Absent ❌</span>"
                  if rollno in absent_list else
                  "<span class='text-success fw-bold'>Present ✅</span>")
        print(f"""
            <tr>
                <td>{sr}</td>
                <td>{record['Subject']}</td>
                <td>{record['AttendanceDate']}</td>
                <td>{status}</td>
            </tr>
        """)
        sr += 1
    print("""
          </tbody>
        </table>
      </div>
    """)
else:
    print("<p class='text-center text-muted'>No lecture attendance records available yet.</p>")

print(f"""
      <div class="text-center mt-4">
        <a href="AttendanceMaster.py?id={student_id}" class="btn">🔙 Back to Dashboard</a>
      </div>
    </div>
  </div>
</div>
""")

import StudentFooter

try:
    cur.close()
    db.close()
except:
    pass
