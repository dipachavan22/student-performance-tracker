#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
cgitb.enable()

print("Content-Type:text/html\n")

import FacultyHeader
import mysql.connector

# Database connection
mydb = mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled="True",
    use_pure="True"
)
mycursor = mydb.cursor()

# Fetch Department Names
mycursor.execute("SELECT DepartmentName FROM departmentmaster")
departments = mycursor.fetchall()

# Fetch Semester Names
mycursor.execute("SELECT SemesterName FROM semestermaster")
semesters = mycursor.fetchall()

print("""
<!-- Page wrapper  -->
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-5 align-self-center">
                <h4 class="page-title">Exam Timetable Entry</h4>
                <div class="d-flex align-items-center">
                    <nav aria-label="breadcrumb">
                        <ol class="breadcrumb">
                            <li class="breadcrumb-item"><a href="index.py">Home</a></li>
                            <li class="breadcrumb-item active" aria-current="page">Exam Timetable</li>
                        </ol>
                    </nav>
                </div>
            </div>
        </div>
    </div>

    <div class="container-fluid">
        <div class="row">
            <div class="col-12">
                <div class="card">
                    <div class="card-body">
                        <h4 class="card-title">Add Exam Timetable</h4>
                        <form class="m-t-30" action="ExamTimeTableBackEnd.py" method="post">
""")

# Department Dropdown
print("""
    <div class="form-group">
        <label for="SelectDepartmentName">Select Department</label>
        <select class="form-control" id="SelectDepartmentName" name="SelectDepartmentName" required>
            <option value="">-- Select Department --</option>
""")
for dept in departments:
    print(f"<option value='{dept[0]}'>{dept[0]}</option>")
print("</select></div>")

# Semester Dropdown
print("""
    <div class="form-group">
        <label for="SelectSemesterName">Select Semester</label>
        <select class="form-control" id="SelectSemesterName" name="SelectSemesterName" required>
            <option value="">-- Select Semester --</option>
""")
for sem in semesters:
    print(f"<option value='{sem[0]}'>{sem[0]}</option>")
print("</select></div>")

# Submit Button
print("""
    <button type="submit" class="btn btn-primary">Submit</button>
</form>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
""")

import footer
