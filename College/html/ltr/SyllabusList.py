#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import sys, os, cgitb, mysql.connector,cgi, http.cookies as Cookie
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

    # ✅ Fetch student details
    cur.execute("""
        SELECT SelectDepartmentName, SelectYear, SelectDivision
        FROM studentadd
        WHERE id = %s
    """, (student_id,))
    student = cur.fetchone()

    if not student:
        print("<h3 class='text-danger text-center mt-4'>⚠️ Student not found!</h3>")
        sys.exit()

    dept = student["SelectDepartmentName"]
    year = student["SelectYear"]
    division_id = student["SelectDivision"]

    # ✅ Convert Division ID → Division Name
    cur.execute("SELECT DivisionName FROM divisionmaster WHERE id = %s", (division_id,))
    div_row = cur.fetchone()
    division_name = div_row["DivisionName"] if div_row else "N/A"

    # ✅ Fetch syllabus records (each record may have its own folder path)
    cur.execute("""
        SELECT id, SubjectName, SyllabusImage, SemesterName
        FROM syllabusmaster
        WHERE DepartmentName=%s AND YearName=%s AND DivisionName=%s
    """, (dept, year, division_name))
    syllabus = cur.fetchall()

except Exception as e:
    print(f"<h3 style='color:red;'>Database connection error: {e}</h3>")
    sys.exit()

# -----------------------------
# Step 3: Display Syllabus Page
# -----------------------------
print(f"""
<div class="container mt-5">
    <div class="card shadow-lg border-0 rounded-4">
        <div class="card-header bg-info text-white text-center rounded-top-4">
            <h3>📘 Subject-wise Syllabus</h3>
        </div>
        <div class="card-body">
            <h5 class="text-center text-muted mb-4">
                {dept} | {year} | Division: {division_name}
            </h5>
""")

if syllabus:
    print("<div class='row justify-content-center'>")
    for s in syllabus:
        # ✅ Dynamically set correct path per record
        image_path = f"../ltr/upload/syllabus/{s['id']}/{s['SyllabusImage']}"
        print(f"""
            <div class="col-md-4 mb-4">
                <div class="card h-100 shadow-sm border-0">
                    
                    <div class="card-body text-center">
                        <h5 class="card-title">{s['SubjectName']}</h5>
                        <p class="text-muted mb-2">Semester: {s['SemesterName']}</p>
                        <a href="{image_path}" download class="btn btn-outline-primary btn-sm">⬇️ Download Syllabus</a>
                    </div>
                </div>
            </div>
        """)
    print("</div>")
else:
    print("<p class='text-center text-muted'>No syllabus available yet for your course.</p>")

print("""
        <div class="text-center mt-4">
            <a href="StudentPanel.py" class="btn btn-secondary px-4">🔙 Back to Dashboard</a>
        </div>
    </div>
</div>
""")

# -----------------------------
# Step 4: Cleanup
# -----------------------------
try:
    cur.close()
    db.close()
except:
    pass

import StudentFooter
