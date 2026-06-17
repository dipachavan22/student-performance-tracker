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
# Step 2: Connect to Database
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

    div_map = {"1": "A", "2": "B", "3": "C"}
    division = div_map.get(div_num, "A")

    cur.execute("""
        SELECT Subject, AttendanceDate, AbsentRollNo, created_at
        FROM studentpracticalattendance
        WHERE Department=%s AND Year=%s AND Division=%s
        ORDER BY AttendanceDate DESC
    """, (dept, year, division))

    attendance = cur.fetchall()

except Exception as e:
    print(f"<h3 style='color:red;'>Database connection error: {e}</h3>")
    sys.exit()

# -----------------------------
# Step 3: Responsive Practical Attendance Table
# -----------------------------
print(f"""
<div class="container mt-4 mb-5">
    <div class="card shadow-lg border-0 rounded-4">
        <div class="card-header bg-success text-white text-center rounded-top-4 py-3">
            <h3 class="mb-0">🧪 Practical Attendance</h3>
        </div>
        <div class="card-body p-3 p-md-4">
            <h5 class="text-center text-muted mb-4">{student_name} | {dept}, {year}, Div {division}</h5>
            <div class="table-responsive">
""")

if attendance:
    print("""
                <table class="table table-bordered table-hover align-middle text-center">
                    <thead class="table-dark">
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
        if rollno in absent_list:
            status = "<span class='text-danger fw-bold'>Absent ❌</span>"
        else:
            status = "<span class='text-success fw-bold'>Present ✅</span>"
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
    """)
else:
    print("<p class='text-center text-muted'>No practical attendance records available yet.</p>")

print(f"""
            </div>
            <div class="text-center mt-4">
                <a href="AttendanceMaster.py?id={student_id}" class="btn btn-secondary px-4">🔙 Back to Dashboard</a>
            </div>
        </div>
    </div>
</div>

<!-- ✅ Responsive Styling -->
<style>
@media (max-width: 768px) {{
    .card-header h3 {{
        font-size: 1.25rem;
    }}
    table {{
        font-size: 0.9rem;
    }}
    .btn {{
        font-size: 0.9rem;
        padding: 8px 16px;
    }}
}}
@media (max-width: 576px) {{
    .container {{
        padding-left: 10px;
        padding-right: 10px;
    }}
    .card-body {{
        padding: 10px;
    }}
    table {{
        font-size: 0.85rem;
    }}
}}
</style>
""")

import StudentFooter

# -----------------------------
# Step 4: Cleanup
# -----------------------------
try:
    cur.close()
    db.close()
except:
    pass
