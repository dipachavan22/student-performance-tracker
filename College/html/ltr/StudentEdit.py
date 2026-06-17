#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import sys
import os
import FacultyHeader  # ✅ keep this if page is for Faculty panel

# Enable CGI debugging
cgitb.enable()
sys.stderr = sys.stdout
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

form = cgi.FieldStorage()
student_id = form.getvalue("id")

if not student_id:
    print("<h3 style='color:red;text-align:center;'>Error: No student ID provided!</h3>")
    import footer
    exit()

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
# Fetch student data
# -----------------------------
mycursor.execute("SELECT * FROM studentadd WHERE id=%s", (student_id,))
student = mycursor.fetchone()
if not student:
    print("<h3 style='color:red;text-align:center;'>Error: Student not found!</h3>")
    exit()

# -----------------------------
# Fetch dropdown data
# -----------------------------
mycursor.execute("SELECT id, DepartmentName FROM departmentmaster ORDER BY DepartmentName ASC")
departments = mycursor.fetchall()

mycursor.execute("SELECT id, YearName FROM yearmaster ORDER BY YearName ASC")
years = mycursor.fetchall()

mycursor.execute("SELECT id, DivisionName FROM divisionmaster ORDER BY DivisionName ASC")
divisions = mycursor.fetchall()

# -----------------------------
# Photo & QRPhoto display logic
# -----------------------------
upload_dir = f"/College/html/ltr/upload/student/{student_id}/"

photo_display = ""
if student.get('Photo'):
    photo_display = f"<img src='{upload_dir}{student['Photo']}' width='100' height='100' class='mt-2 border rounded'>"

qrphoto_display = ""
if student.get('QRPhoto'):
    qrphoto_display = f"<img src='{upload_dir}{student['QRPhoto']}' width='100' height='100' class='mt-2 border rounded'>"

# -----------------------------
# HTML Form
# -----------------------------
print(f"""
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-5 align-self-center">
                <h4 class="page-title">Edit Student</h4>
                <nav aria-label="breadcrumb">
                    <ol class="breadcrumb">
                        <li class="breadcrumb-item"><a href="FacultyDashboard.py">Home</a></li>
                        <li class="breadcrumb-item active">Edit Student</li>
                    </ol>
                </nav>
            </div>
        </div>
    </div>

    <div class="container-fluid">
        <div class="row">
            <div class="col-12">
                <div class="card shadow-lg p-3 mb-5 bg-white rounded">
                    <div class="card-body">
                        <h4 class="card-title mb-4 text-primary">Student Details</h4>
                        <form class="m-t-30" action="StudentUpdate.py?id={student_id}" method="post" enctype="multipart/form-data">
""")

# -----------------------------
# Input fields
# -----------------------------
print(f"""
<div class="form-group">
    <label>First Name</label>
    <input type="text" class="form-control" name="FirstName" value="{student['FirstName']}" required>
</div>

<div class="form-group">
    <label>Middle Name</label>
    <input type="text" class="form-control" name="MiddleName" value="{student.get('MiddleName','')}">
</div>

<div class="form-group">
    <label>Last Name</label>
    <input type="text" class="form-control" name="LastName" value="{student['LastName']}" required>
</div>

<div class="form-group">
    <label>Gender</label>
    <select class="form-control" name="Gender" required>
        <option value="">Select Gender</option>
        <option value="Male" {"selected" if student['Gender']=="Male" else ""}>Male</option>
        <option value="Female" {"selected" if student['Gender']=="Female" else ""}>Female</option>
        <option value="Other" {"selected" if student['Gender']=="Other" else ""}>Other</option>
    </select>
</div>

<div class="form-group">
    <label>Date of Birth</label>
    <input type="date" class="form-control" name="DateOfBirth" value="{student['DateOfBirth']}" required>
</div>

<div class="form-group">
    <label>Select Department</label>
    <select class="form-control" name="SelectDepartmentName" required>
        <option value="">Select Department</option>
""")

for dept in departments:
    selected = "selected" if dept["DepartmentName"] == student["SelectDepartmentName"] else ""
    print(f'<option value="{dept["DepartmentName"]}" {selected}>{dept["DepartmentName"]}</option>')

print("""
    </select>
</div>

<div class="form-group">
    <label>Select Year</label>
    <select class="form-control" name="SelectYear" required>
        <option value="">Select Year</option>
""")

for y in years:
    selected = "selected" if y["YearName"] == student["SelectYear"] else ""
    print(f'<option value="{y["YearName"]}" {selected}>{y["YearName"]}</option>')

print("""
    </select>
</div>

<div class="form-group">
    <label>Select Division</label>
    <select class="form-control" name="SelectDivision" required>
        <option value="">Select Division</option>
""")

for div in divisions:
    selected = "selected" if str(div["id"]) == str(student["SelectDivision"]) else ""
    print(f'<option value="{div["id"]}" {selected}>{div["DivisionName"]}</option>')

# -----------------------------
# Address and Misc Fields
# -----------------------------
print(f"""
    </select>
</div>

<div class="form-group">
    <label>Roll No</label>
    <input type="text" class="form-control" name="RolINo" value="{student['RolINo']}" required>
</div>

<div class="form-group">
    <label>Street</label>
    <input type="text" class="form-control" name="Street" value="{student.get('Street','')}" required>
</div>

<div class="form-group">
    <label>City</label>
    <input type="text" class="form-control" name="City" value="{student['City']}" required>
</div>

<div class="form-group">
    <label>Pin Code</label>
    <input type="text" class="form-control" name="PinCode" value="{student.get('Pin Code','')}" maxlength="6" required>
</div>

<div class="form-group">
    <label>Parent Aadhar No</label>
    <input type="text" class="form-control" name="ParentAadharNo" value="{student.get('ParentAadharNo','')}" maxlength="12" required>
</div>

<div class="form-group">
    <label>Email</label>
    <input type="email" class="form-control" name="Email" value="{student.get('Email','')}" required>
</div>

<div class="form-group">
    <label>Password</label>
    <input type="password" class="form-control" name="Password" value="{student.get('Password','')}" required>
</div>

<!-- ✅ Student Photo -->
<div class="form-group">
    <label>Student Photo</label>
    <input type="file" class="form-control" name="Photo">
    {photo_display}
    <small class="form-text text-muted">Upload a new photo only if you want to change it.</small>
</div>

<!-- ✅ QR Photo -->
<div class="form-group">
    <label>QR Photo</label>
    <input type="file" class="form-control" name="QRPhoto">
    {qrphoto_display}
    <small class="form-text text-muted">Upload a new QR photo only if you want to change it.</small>
</div>

<div class="text-center mt-4">
    <button type="submit" class="btn btn-success px-4">Update Student</button>
    <a href="StudentList.py" class="btn btn-secondary px-4">Cancel</a>
</div>
</form>
</div>
</div>
</div>
</div>
</div>
</div>
""")

# -----------------------------
# Cleanup
# -----------------------------
mycursor.close()
mydb.close()
import footer
