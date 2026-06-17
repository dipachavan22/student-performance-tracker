#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import sys
import FacultyHeader

# Enable CGI debugging
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

form = cgi.FieldStorage()
id = form.getvalue("id")

if not id:
    print("<script>alert('No record selected!');window.location.href='StudentPracticalAttendanceList.py';</script>")
    sys.exit()

# DB connection
mydb = mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor(dictionary=True)

# Fetch record
mycursor.execute("SELECT * FROM studentpracticalattendance WHERE id=%s", (id,))
record = mycursor.fetchone()
if not record:
    print("<h3 style='color:red;text-align:center;'>Record not found!</h3>")
    sys.exit()

# Fetch dropdowns
mycursor.execute("SELECT CONCAT(FirstName,' ',MiddleName,' ',LastName) AS FullName FROM studentadd ORDER BY FirstName ASC")
students = mycursor.fetchall()

mycursor.execute("SELECT DepartmentName FROM departmentmaster ORDER BY DepartmentName ASC")
departments = mycursor.fetchall()

mycursor.execute("SELECT YearName FROM yearmaster ORDER BY YearName ASC")
years = mycursor.fetchall()

mycursor.execute("SELECT SemesterName FROM semestermaster ORDER BY SemesterName ASC")
semesters = mycursor.fetchall()

mycursor.execute("SELECT DivisionName FROM divisionmaster ORDER BY DivisionName ASC")
divisions = mycursor.fetchall()

mycursor.execute("SELECT SubjectName FROM addsubject ORDER BY SubjectName ASC")
subjects = mycursor.fetchall()

# HTML Form
print(f"""
<div class="page-wrapper">
    <div class="container-fluid">
        <div class="card">
            <div class="card-body">
                <form action="StudentPracticalAttendanceUpdate.py" method="post">
                    <input type="hidden" name="id" value="{record['id']}">

                    <div class="form-group">
                        <label>Student Name</label>
                        <select class="form-control" name="StudentName" required>
                            <option value="">Select Student</option>
""")
for s in students:
    sel = "selected" if s["FullName"] == record["StudentName"] else ""
    print(f'<option value="{s["FullName"]}" {sel}>{s["FullName"]}</option>')

print("</select></div>")

# Department
print('<div class="form-group"><label>Department</label><select class="form-control" name="Department" required>')
for d in departments:
    sel = "selected" if d["DepartmentName"] == record["Department"] else ""
    print(f'<option value="{d["DepartmentName"]}" {sel}>{d["DepartmentName"]}</option>')
print("</select></div>")

# Year
print('<div class="form-group"><label>Year</label><select class="form-control" name="Year" required>')
for y in years:
    sel = "selected" if y["YearName"] == record["Year"] else ""
    print(f'<option value="{y["YearName"]}" {sel}>{y["YearName"]}</option>')
print("</select></div>")

# Semester
print('<div class="form-group"><label>Semester</label><select class="form-control" name="Semester" required>')
for sem in semesters:
    sel = "selected" if sem["SemesterName"] == record["Semester"] else ""
    print(f'<option value="{sem["SemesterName"]}" {sel}>{sem["SemesterName"]}</option>')
print("</select></div>")

# Division
print('<div class="form-group"><label>Division</label><select class="form-control" name="Division" required>')
for div in divisions:
    sel = "selected" if div["DivisionName"] == record["Division"] else ""
    print(f'<option value="{div["DivisionName"]}" {sel}>{div["DivisionName"]}</option>')
print("</select></div>")

# Subject
print('<div class="form-group"><label>Subject</label><select class="form-control" name="Subject" required>')
for sub in subjects:
    sel = "selected" if sub["SubjectName"] == record["Subject"] else ""
    print(f'<option value="{sub["SubjectName"]}" {sel}>{sub["SubjectName"]}</option>')
print("</select></div>")

# Attendance Date and Absent RollNo
print(f"""
<div class="form-group">
    <label>Attendance Date</label>
    <input type="date" class="form-control" name="AttendanceDate" value="{record['AttendanceDate']}" required>
</div>

<div class="form-group">
    <label>Absent Roll No (comma-separated)</label>
    <input type="text" class="form-control" name="AbsentRollNo" value="{record['AbsentRollNo'] or ''}">
</div>

<button type="submit" class="btn btn-success">Update Attendance</button>
<a href="StudentPracticalAttendanceList.py" class="btn btn-secondary">Cancel</a>
""")

mycursor.close()
mydb.close()
import footer
