#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import sys, os, cgi, cgitb, mysql.connector, http.cookies as Cookie
import StudentHeader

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
        user="root",
        password="",
        database="college",
        ssl_disabled=True,
        use_pure=True
    )
    cur = db.cursor(dictionary=True)
except Exception as e:
    print(f"<h3 style='color:red;'>Database connection error: {e}</h3>")
    sys.exit()

# -----------------------------
# Step 3: Fetch Student Info + Division Name
# -----------------------------
cur.execute("""
    SELECT s.SelectDepartmentName AS DepartmentName, 
           s.SelectYear AS Year, 
           'I' AS SemesterName, 
           s.SelectDivision AS DivisionID,
           d.DivisionName,
           CONCAT(s.FirstName, ' ', s.MiddleName, ' ', s.LastName) AS FullName
    FROM studentadd s
    LEFT JOIN divisionmaster d ON s.SelectDivision = d.id
    WHERE s.id=%s
""", (student_id,))
student = cur.fetchone()

if not student:
    print("<h3 class='text-danger text-center mt-4'>⚠️ Student not found!</h3>")
    sys.exit()

dept = student['DepartmentName']
year = student['Year']
sem = student['SemesterName']
div = student['DivisionName']  # ✅ Actual division name (A/B/C)
name = student['FullName']

# -----------------------------
# Step 4: Fetch Assignments
# -----------------------------
cur.execute("""
    SELECT Subject, ExamType, AssignmentImage
    FROM assignmentmaster
    WHERE DepartmentName=%s AND Year=%s AND SemesterName=%s AND Division=%s
    ORDER BY id DESC
""", (dept, year, sem, div))

records = cur.fetchall()

# -----------------------------
# Step 5: Display Page
# -----------------------------
print(f"""
<div class='container mt-5'>
    <div class='card shadow-lg border-0 rounded-4'>
        <div class='card-header bg-primary text-white text-center rounded-top-4'>
            <h3>📝 Assignments</h3>
        </div>
        <div class='card-body'>
            <h5 class='text-center mb-4'>
                Student: <strong>{name}</strong> | Department: {dept} | Year: {year} | Division: {div}
            </h5>
""")

if not records:
    print("<p class='text-center text-danger'>⚠️ No assignments uploaded yet.</p>")
else:
    print("<div class='row justify-content-center'>")
    for row in records:
        image_path = f"../ltr/assignment_uploads/{row['AssignmentImage']}"
        print(f"""
        <div class='col-md-4 mb-4'>
            <div class='card h-100 shadow-sm'>
                <img src='{image_path}' class='card-img-top' alt='{row['Subject']}' style='height:220px; object-fit:cover; border-radius: 10px 10px 0 0;'>
                <div class='card-body text-center'>
                    <h5 class='card-title'>{row['Subject']}</h5>
                    <p class='card-text'><strong>Exam Type:</strong> {row['ExamType']}</p>
                </div>
            </div>
        </div>
        """)
    print("</div>")


print("""
       
            <div class="text-center mt-4">
                <a href="StudentPanel.py" class="btn btn-secondary px-4">🔙 Back to Dashboard</a>
            </div>
        </div>
    </div>
</div>
""")



import StudentFooter

# -----------------------------
# Step 6: Close DB
# -----------------------------
try:
    cur.close()
    db.close()
except:
    pass
