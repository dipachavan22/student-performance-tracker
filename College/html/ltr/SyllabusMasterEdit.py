#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector

cgitb.enable()
print("Content-Type:text/html\n")
import FacultyHeader

form = cgi.FieldStorage()
syllabus_id = form.getvalue("id")

if not syllabus_id:
    print("<h3>Error: Syllabus ID missing!</h3>")
    import footer
    exit()

# DB connection
mydb = mysql.connector.connect(
    host="localhost",
    port="3306",
    user="",
    password="",
    database="college",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor()

# Fetch existing record
mycursor.execute("SELECT * FROM syllabusmaster WHERE id=%s", (syllabus_id,))
record = mycursor.fetchone()
if not record:
    print("<h3>Error: Syllabus record not found!</h3>")
    import footer
    exit()

syllabus_id, DepartmentName, YearName, SemesterName, DivisionName, SubjectName, SyllabusImage = record
file_path = f"/College/html/ltr/upload/syllabus/{syllabus_id}/{SyllabusImage}"

# Fetch dropdown options
mycursor.execute("SELECT DISTINCT DepartmentName FROM syllabusmaster")
departments = mycursor.fetchall()
mycursor.execute("SELECT DISTINCT YearName FROM syllabusmaster")
years = mycursor.fetchall()
mycursor.execute("SELECT DISTINCT SemesterName FROM syllabusmaster")
semesters = mycursor.fetchall()
mycursor.execute("SELECT DISTINCT DivisionName FROM syllabusmaster")
divisions = mycursor.fetchall()
mycursor.execute("SELECT DISTINCT SubjectName FROM addsubject")
subjects = mycursor.fetchall()

# Show edit form
print(f"""
<div class="page-wrapper">
    <div class="container-fluid">
        <h2>Edit Syllabus ID {syllabus_id}</h2>
        <form method="post" enctype="multipart/form-data" action="SyllabusMasterUpdate.py?id={syllabus_id}">
            <div class="form-group">
                <label>Department Name:</label>
                <select class="form-control" name="DepartmentName" required>
                    <option value="">--Select Department--</option>
""")
for d in departments:
    selected = "selected" if d[0] == DepartmentName else ""
    print(f'<option value="{d[0]}" {selected}>{d[0]}</option>')

print("""</select></div><br>
<div class="form-group">
<label>Year Name:</label>
<select class="form-control" name="YearName" required>
<option value="">--Select Year--</option>
""")
for y in years:
    selected = "selected" if y[0] == YearName else ""
    print(f'<option value="{y[0]}" {selected}>{y[0]}</option>')

print("""</select></div><br>
<div class="form-group">
<label>Semester Name:</label>
<select class="form-control" name="SemesterName" required>
<option value="">--Select Semester--</option>
""")
for s in semesters:
    selected = "selected" if s[0] == SemesterName else ""
    print(f'<option value="{s[0]}" {selected}>{s[0]}</option>')

print("""</select></div><br>
<div class="form-group">
<label>Division Name:</label>
<select class="form-control" name="DivisionName" required>
<option value="">--Select Division--</option>
""")
for div in divisions:
    selected = "selected" if div[0] == DivisionName else ""
    print(f'<option value="{div[0]}" {selected}>{div[0]}</option>')

print("""</select></div><br>
<div class="form-group">
<label>Subject Name:</label>
<select class="form-control" name="SubjectName" required>
<option value="">--Select Subject--</option>
""")
for sub in subjects:
    selected = "selected" if sub[0] == SubjectName else ""
    print(f'<option value="{sub[0]}" {selected}>{sub[0]}</option>')

print(f"""
</select></div><br>
<div class="form-group">
<label>Current File:</label> <a href="{file_path}" target="_blank">View File</a>
</div><br>
<div class="form-group">
<label>Upload New File (Optional):</label>
<input type="file" name="SyllabusImage">
</div><br>
<button type="submit" name="submit" class="btn btn-primary">Update Syllabus</button>
</form>
    </div>
</div>
""")
import footer
