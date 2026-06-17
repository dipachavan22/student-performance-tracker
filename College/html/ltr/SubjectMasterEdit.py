#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import HODHeader
cgitb.enable()
print("Content-Type:text/html\n")

form = cgi.FieldStorage()
subject_id = form.getvalue("id")

if not subject_id:
    print("<script>alert('Invalid Request: Missing ID');location.href='SubjectMasterList.py';</script>")
    exit()

# Connect Database
mydb = mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled="True",
    use_pure="True"
)
cur = mydb.cursor()

# Fetch master table data for dropdowns
cur.execute("SELECT DepartmentName FROM departmentmaster")
departments = cur.fetchall()

cur.execute("SELECT YearName FROM yearmaster")
years = cur.fetchall()

cur.execute("SELECT SemesterName FROM semestermaster")
semesters = cur.fetchall()

cur.execute("SELECT ExamType FROM examtypemaster")
examtypes = cur.fetchall()

cur.execute("SELECT DivisionName FROM divisionmaster")
divisions = cur.fetchall()

# Fetch selected subject record
cur.execute("SELECT id, DepartmentName, YearName, SemesterName, ExamType, DivisionName, SubjectName FROM subjectmaster WHERE id=%s", (subject_id,))
subject = cur.fetchone()

if not subject:
    print("<script>alert('Record not found!');location.href='SubjectMasterList.py';</script>")
    exit()

id, DepartmentName, YearName, SemesterName, ExamType, DivisionName, SubjectName = subject

print(f"""
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-5 align-self-center">
                <h4 class="page-title">Edit Subject Master</h4>
                <div class="d-flex align-items-center">
                    <nav aria-label="breadcrumb">
                        <ol class="breadcrumb">
                            <li class="breadcrumb-item"><a href="index.py">Home</a></li>
                            <li class="breadcrumb-item"><a href="SubjectMasterList.py">Subject Master</a></li>
                            <li class="breadcrumb-item active" aria-current="page">Edit Subject</li>
                        </ol>
                    </nav>
                </div>
            </div>
        </div>
    </div>

    <div class="container-fluid">
        <div class="card">
            <div class="card-body">
                <h4 class="card-title">Update Subject</h4>
                <form method="post" action="SubjectMasterUpdate.py">
                    <input type="hidden" name="id" value="{id}">
""")

# Department Dropdown
print("""
<div class="form-group">
    <label for="DepartmentName">Select Department</label>
    <select class="form-control" id="DepartmentName" name="DepartmentName" required>
        <option value="">-- Select Department --</option>
""")
for dept in departments:
    selected = "selected" if dept[0] == DepartmentName else ""
    print(f"<option value='{dept[0]}' {selected}>{dept[0]}</option>")
print("</select></div>")

# Year Dropdown
print("""
<div class="form-group">
    <label for="YearName">Select Year</label>
    <select class="form-control" id="YearName" name="YearName" required>
        <option value="">-- Select Year --</option>
""")
for year in years:
    selected = "selected" if year[0] == YearName else ""
    print(f"<option value='{year[0]}' {selected}>{year[0]}</option>")
print("</select></div>")

# Semester Dropdown
print("""
<div class="form-group">
    <label for="SemesterName">Select Semester</label>
    <select class="form-control" id="SemesterName" name="SemesterName" required>
        <option value="">-- Select Semester --</option>
""")
for sem in semesters:
    selected = "selected" if sem[0] == SemesterName else ""
    print(f"<option value='{sem[0]}' {selected}>{sem[0]}</option>")
print("</select></div>")

# Exam Type Dropdown
print("""
<div class="form-group">
    <label for="ExamType">Select Exam Type</label>
    <select class="form-control" id="ExamType" name="ExamType" required>
        <option value="">-- Select Exam Type --</option>
""")
for ex in examtypes:
    selected = "selected" if ex[0] == ExamType else ""
    print(f"<option value='{ex[0]}' {selected}>{ex[0]}</option>")
print("</select></div>")

# Division Dropdown
print("""
<div class="form-group">
    <label for="DivisionName">Select Division</label>
    <select class="form-control" id="DivisionName" name="DivisionName" required>
        <option value="">-- Select Division --</option>
""")
for div in divisions:
    selected = "selected" if div[0] == DivisionName else ""
    print(f"<option value='{div[0]}' {selected}>{div[0]}</option>")
print("</select></div>")

# Subject name input
print(f"""
<div class="form-group">
    <label for="SubjectName">Enter Subject Name</label>
    <input type="text" class="form-control" id="SubjectName" name="SubjectName" value="{SubjectName}" required>
</div>

<button type="submit" class="btn btn-success">Update Subject</button>
<a href="SubjectMasterList.py" class="btn btn-secondary">Cancel</a>
</form>
</div>
</div>
</div>
</div>
</div>
""")

import footer
