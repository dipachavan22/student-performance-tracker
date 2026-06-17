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

    # ✅ Get student's department, year, and division ID
    cur.execute("""
        SELECT SelectDepartmentName, SelectYear, SelectDivision
        FROM studentadd
        WHERE id = %s
    """, (student_id,))
    student = cur.fetchone()

    if not student:
        print("<h3 class='text-danger text-center mt-4'>⚠️ Student not found!</h3>")
        sys.exit()

    dept = student['SelectDepartmentName']
    year = student['SelectYear']
    division_id = student['SelectDivision']

    # ✅ Convert Division ID → Division Name
    cur.execute("SELECT DivisionName FROM divisionmaster WHERE id = %s", (division_id,))
    div_result = cur.fetchone()
    division_name = div_result['DivisionName'] if div_result else 'N/A'

    # ✅ Fetch subjects from subjectmaster
    cur.execute("""
        SELECT SubjectName, ExamType, SemesterName
        FROM subjectmaster
        WHERE DepartmentName=%s AND YearName=%s AND DivisionName=%s
    """, (dept, year, division_name))
    subjects = cur.fetchall()

except Exception as e:
    print(f"<h3 style='color:red;'>Database Error: {e}</h3>")
    sys.exit()

# -----------------------------
# Step 3: Display Subject List
# -----------------------------
print(f"""
<div class="container mt-5">
    <div class="card shadow-lg border-0 rounded-4">
        <div class="card-header bg-info text-white text-center rounded-top-4">
            <h3>📚 Subject List</h3>
        </div>
        <div class="card-body">
            <h5 class="text-center text-muted mb-3">
                Department: {dept} | Year: {year} | Division: {division_name}
            </h5>
""")

if subjects:
    print("""
            <div class="table-responsive">
                <table class="table table-striped table-hover align-middle text-center">
                    <thead class="table-primary">
                        <tr>
                            <th>Sr. No.</th>
                            <th>Subject Name</th>
                            <th>Semester</th>
                            <th>Exam Type</th>
                        </tr>
                    </thead>
                    <tbody>
    """)
    for i, sub in enumerate(subjects, start=1):
        print(f"""
                        <tr>
                            <td>{i}</td>
                            <td>{sub['SubjectName']}</td>
                            <td>{sub['SemesterName']}</td>
                            <td>{sub['ExamType']}</td>
                        </tr>
        """)
    print("""
                    </tbody>
                </table>
            </div>
    """)
else:
    print("<p class='text-center text-muted'>No subjects found for your class.</p>")

print("""
            <div class="text-center mt-4">
                <a href="StudentPanel.py" class="btn btn-secondary px-4">🔙 Back to Dashboard</a>
            </div>
        </div>
    </div>
</div>
""")

# -----------------------------
# Step 4: Close DB connection
# -----------------------------
try:
    cur.close()
    db.close()
except:
    pass
import StudentFooter
