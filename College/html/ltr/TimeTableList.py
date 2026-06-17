#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import sys, os, cgitb,cgi, mysql.connector, http.cookies as Cookie
import StudentHeader

# Enable debugging
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')



# -----------------------------
# Step 1: Get Student ID from URL
# -----------------------------
form = cgi.FieldStorage()
student_id = form.getvalue("id")

if not student_id:
    print("<h3 style='color:red; text-align:center;'>⚠️ Missing Student ID! Please go back to Dashboard.</h3>")
    sys.exit()

# -----------------------------
# Step 2: Connect to database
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

    # ✅ Get student's department, year, division
    cur.execute("""
        SELECT SelectDepartmentName, SelectYear, SelectDivision
        FROM studentadd
        WHERE id=%s
    """, (student_id,))
    student = cur.fetchone()

    if not student:
        print("<h3 class='text-danger text-center mt-4'>⚠️ Student not found!</h3>")
        sys.exit()

    dept = student["SelectDepartmentName"]
    year = student["SelectYear"]
    div_num = str(student["SelectDivision"])

    # ✅ Convert division number → letter
    div_map = {"1": "A", "2": "B", "3": "C"}
    division = div_map.get(div_num, "A")

    # ✅ Fetch all timetable records for that department/year/division
    cur.execute("""
        SELECT DepartmentName, YearName, SemesterName, ExamType, DivisionName, SubjectName
        FROM subjectmaster
        WHERE DepartmentName=%s AND YearName=%s AND DivisionName=%s
    """, (dept, year, division))
    exam_data = cur.fetchall()

except Exception as e:
    print(f"<h3 style='color:red;'>Database error: {e}</h3>")
    sys.exit()

# -----------------------------
# Step 3: Display Exam Timetable
# -----------------------------
print(f"""
<div class="container mt-5">
    <div class="card shadow-lg border-0 rounded-4">
        <div class="card-header bg-warning text-dark text-center rounded-top-4">
            <h3>🗓️ Exam Time Table</h3>
        </div>
        <div class="card-body">
            <h5 class="text-center text-muted mb-4">
                {dept} | {year} | Division {division}
            </h5>
            <div class="row justify-content-center">
""")

if exam_data:
    for e in exam_data:
        sem = e["SemesterName"]
        exam_type = e["ExamType"]

        # ✅ File naming format example: BBA_I_Internal_A.png
        img_filename = f"{dept}_{sem}_{exam_type}_{division}.png"
        img_path = f"../ltr/upload/exam_timetable/{img_filename}"
        full_path = f"C:/xampp/htdocs/College/html/ltr/upload/exam_timetable/{img_filename}"

        if not os.path.exists(full_path):
            print(f"""
            <div class="col-md-6 mb-4">
                <div class="alert alert-secondary text-center">
                    📄 Timetable for <b>{sem} - {exam_type}</b> not uploaded yet.
                </div>
            </div>
            """)
        else:
            print(f"""
            <div class="col-md-6 mb-4">
                <div class="card shadow-sm border-0">
                    <img src="{img_path}" alt="Exam Timetable" class="card-img-top" style="height:350px; object-fit:contain;">
                    <div class="card-body text-center">
                        <p class="card-text text-muted">
                            Semester: {sem}<br>Type: {exam_type}
                        </p>
                        <a href="{img_path}" download class="btn btn-outline-primary btn-sm">⬇️ Download</a>
                    </div>
                </div>
            </div>
            """)
else:
    print("<p class='text-center text-muted'>No exam timetable data found for your course.</p>")

print("""
            </div>
            <div class="text-center mt-4">
                <a href="StudentPanel.py" class="btn btn-secondary px-4">🔙 Back to Dashboard</a>
            </div>
        </div>
    </div>
</div>
""")

import StudentFooter

# Cleanup
try:
    cur.close()
    db.close()
except:
    pass
