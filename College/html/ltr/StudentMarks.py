#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import FacultyHeader
   # ✅ Added footer import

cgitb.enable()
print("Content-Type:text/html; charset=utf-8\n")

# -----------------------------
# Database connection
# -----------------------------
mydb = mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor(dictionary=True)

# -----------------------------
# Fetch dropdown data
# -----------------------------
# Students (Full Name + Roll No)
mycursor.execute("""
    SELECT id, CONCAT(FirstName, ' ', MiddleName, ' ', LastName) AS FullName, RolINo 
    FROM studentadd 
    ORDER BY FirstName ASC
""")
students = mycursor.fetchall()

# Departments
mycursor.execute("SELECT id, DepartmentName FROM departmentmaster ORDER BY DepartmentName ASC")
departments = mycursor.fetchall()

# Years
mycursor.execute("SELECT id, YearName FROM yearmaster ORDER BY YearName ASC")
years = mycursor.fetchall()

# Divisions
mycursor.execute("SELECT id, DivisionName FROM divisionmaster ORDER BY DivisionName ASC")
divisions = mycursor.fetchall()

# Subjects
mycursor.execute("SELECT id, SubjectName FROM addsubject ORDER BY SubjectName ASC")
subjects = mycursor.fetchall()

# Semesters
mycursor.execute("SELECT id, SemesterName FROM semestermaster ORDER BY SemesterName ASC")
semesters = mycursor.fetchall()


# -----------------------------
# HTML Form
# -----------------------------
print("""
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-5 align-self-center">
                <h4 class="page-title">Upload Student Marks</h4>
                <nav aria-label="breadcrumb">
                    <ol class="breadcrumb">
                        <li class="breadcrumb-item"><a href="index.py">Home</a></li>
                        <li class="breadcrumb-item active">Student Marks</li>
                    </ol>
                </nav>
            </div>
        </div>
    </div>

    <div class="container-fluid">
        <div class="row">
            <div class="col-12">
                <div class="card">
                    <div class="card-body">
                        <h4 class="card-title">Enter Marks</h4>
                        <form class="m-t-30" action="StudentMarksBackEnd.py" method="post">
""")

# Student dropdown
print('<div class="form-group"><label>Student Name</label><select class="form-control" name="StudentName" required>')
print('<option value="">Select Student</option>')
for s in students:
    print(f'<option value="{s["FullName"]}">{s["FullName"]}</option>')
print('</select></div>')

# Department dropdown
print('<div class="form-group"><label>Department</label><select class="form-control" name="Department" required>')
print('<option value="">Select Department</option>')
for d in departments:
    print(f'<option value="{d["DepartmentName"]}">{d["DepartmentName"]}</option>')
print('</select></div>')

# Year dropdown
print('<div class="form-group"><label>Year</label><select class="form-control" name="Year" required>')
print('<option value="">Select Year</option>')
for y in years:
    print(f'<option value="{y["YearName"]}">{y["YearName"]}</option>')
print('</select></div>')

# Semester dropdown
print('<div class="form-group"><label>Semester</label><select class="form-control" name="Semester" required>')
print('<option value="">Select Semester</option>')
for sem in semesters:
    print(f'<option value="{sem["SemesterName"]}">{sem["SemesterName"]}</option>')
print('</select></div>')

# Division dropdown
print('<div class="form-group"><label>Division</label><select class="form-control" name="Division" required>')
print('<option value="">Select Division</option>')
for div in divisions:
    print(f'<option value="{div["DivisionName"]}">{div["DivisionName"]}</option>')
print('</select></div>')

# Roll No dropdown
print('<div class="form-group"><label>Roll No</label><select class="form-control" name="RollNo" required>')
print('<option value="">Select Roll No</option>')
for s in students:
    print(f'<option value="{s["RolINo"]}">{s["RolINo"]}</option>')
print('</select></div>')

# Subject dropdown
print('<div class="form-group"><label>Subject</label><select class="form-control" name="Subject" required>')
print('<option value="">Select Subject</option>')
for sub in subjects:
    print(f'<option value="{sub["SubjectName"]}">{sub["SubjectName"]}</option>')
print('</select></div>')

# Obtain Marks input
print('<div class="form-group"><label>Obtain Marks</label>')
print('<input type="number" class="form-control" name="ObtainMarks" required min="0" max="100">')
print('</div>')

# ✅ Total Marks input
print('<div class="form-group"><label>Total Marks</label>')
print('<input type="number" class="form-control" name="TotalMarks" required min="1" max="100">')
print('</div>')

# ✅ Status dropdown (Pass / Fail)
print('<div class="form-group"><label>Status</label>')
print('<select class="form-control" name="Status" required>')
print('<option value="">Select Status</option>')
print('<option value="Pass">Pass</option>')
print('<option value="Fail">Fail</option>')
print('</select></div>')

# Submit button
print('<button type="submit" class="btn btn-primary">Submit Marks</button>')

print("""
                        </form>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
""")

# Close DB connection
mycursor.close()
mydb.close()

# ✅ Import footer
import footer
