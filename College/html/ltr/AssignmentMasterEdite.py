#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import os
cgitb.enable()
import FacultyHeader

print("Content-Type:text/html\n")

form = cgi.FieldStorage()
assignment_id = form.getvalue("id")

# ----------------------------
# Database Connection
# ----------------------------
mydb = mysql.connector.connect(
    host="localhost",
    port="3306",
    user="",
    password="",
    database="college",
    ssl_disabled="True",
    use_pure="True"
)
mycursor = mydb.cursor()

# Fetch existing assignment record
mycursor.execute("SELECT * FROM assignmentmaster WHERE id = %s", (assignment_id,))
assignment = mycursor.fetchone()

if not assignment:
    print("<h3 style='color:red;'>No record found!</h3>")
    exit()

aid, DepartmentName, Year, SemesterName, Division, ExamType, Subject, AssignmentImage = assignment

# Dropdown data fetching
mycursor.execute("SELECT DepartmentName FROM departmentmaster")
departments = mycursor.fetchall()

mycursor.execute("SELECT YearName FROM yearmaster")
years = mycursor.fetchall()

mycursor.execute("SELECT SemesterName FROM semestermaster")
semesters = mycursor.fetchall()

mycursor.execute("SELECT DivisionName FROM divisionmaster")
divisions = mycursor.fetchall()

mycursor.execute("SELECT ExamType FROM examtypemaster")
examtypes = mycursor.fetchall()

mycursor.execute("SELECT SubjectName FROM addsubject")
subjects = mycursor.fetchall()

# ----------------------------
# HTML Form
# ----------------------------
print(f"""
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-5 align-self-center">
                <h4 class="page-title">Edit Assignment</h4>
                <div class="d-flex align-items-center">
                    <nav aria-label="breadcrumb">
                        <ol class="breadcrumb">
                            <li class="breadcrumb-item"><a href="index.py">Home</a></li>
                            <li class="breadcrumb-item"><a href="AssignmentMasterList.py">Assignment Master</a></li>
                            <li class="breadcrumb-item active" aria-current="page">Edit</li>
                        </ol>
                    </nav>
                </div>
            </div>
        </div>
    </div>

    <div class="container-fluid">
        <div class="row">
            <div class="col-12">
                <div class="card shadow">
                    <div class="card-body">
                        <h4 class="card-title">Update Assignment Details</h4>
                        <form class="mt-4" action="AssignmentMasterUpdate.py" enctype="multipart/form-data" method="post">

                            <input type="hidden" name="id" value="{aid}">

                            <!-- Department -->
                            <div class="form-group">
                                <label for="SelectDepartmentName">Select Department</label>
                                <select class="form-control" id="SelectDepartmentName" name="SelectDepartmentName" required>
                                    <option value="">-- Select Department --</option>""")

for dept in departments:
    selected = "selected" if dept[0] == DepartmentName else ""
    print(f"<option value='{dept[0]}' {selected}>{dept[0]}</option>")

print("""                                </select>
                            </div>
""")

# Year
print(f"""
                            <div class="form-group">
                                <label for="SelectYear">Select Year</label>
                                <select class="form-control" id="SelectYear" name="SelectYear" required>
                                    <option value="">-- Select Year --</option>
""")

for year in years:
    selected = "selected" if year[0] == Year else ""
    print(f"<option value='{year[0]}' {selected}>{year[0]}</option>")

print("""                                </select>
                            </div>
""")

# Semester
print("""
                            <div class="form-group">
                                <label for="SelectSemesterName">Select Semester</label>
                                <select class="form-control" id="SelectSemesterName" name="SelectSemesterName" required>
                                    <option value="">-- Select Semester --</option>
""")

for sem in semesters:
    selected = "selected" if sem[0] == SemesterName else ""
    print(f"<option value='{sem[0]}' {selected}>{sem[0]}</option>")

print("""                                </select>
                            </div>
""")

# Division
print("""
                            <div class="form-group">
                                <label for="SelectDivision">Select Division</label>
                                <select class="form-control" id="SelectDivision" name="SelectDivision" required>
                                    <option value="">-- Select Division --</option>
""")

for div in divisions:
    selected = "selected" if div[0] == Division else ""
    print(f"<option value='{div[0]}' {selected}>{div[0]}</option>")

print("""                                </select>
                            </div>
""")

# Exam Type
print("""
                            <div class="form-group">
                                <label for="SelectExamType">Select Exam Type</label>
                                <select class="form-control" id="SelectExamType" name="SelectExamType" required>
                                    <option value="">-- Select Exam Type --</option>
""")

for et in examtypes:
    selected = "selected" if et[0] == ExamType else ""
    print(f"<option value='{et[0]}' {selected}>{et[0]}</option>")

print("""                                </select>
                            </div>
""")

# Subject
print("""
                            <div class="form-group">
                                <label for="SelectSubject">Select Subject</label>
                                <select class="form-control" id="SelectSubject" name="SelectSubject" required>
                                    <option value="">-- Select Subject --</option>
""")

for sub in subjects:
    selected = "selected" if sub[0] == Subject else ""
    print(f"<option value='{sub[0]}' {selected}>{sub[0]}</option>")

print(f"""                                </select>
                            </div>

                            <!-- File Upload -->
                            <div class="form-group">
                                <label for="AssignmentImage">Upload New Assignment File (optional)</label>
                                <input type="file" class="form-control" id="AssignmentImage" name="AssignmentImage">
                                <p class="mt-2">Current File: 
                                    <a href="/College/html/ltr/assignment_uploads/{AssignmentImage}" target="_blank">{AssignmentImage}</a>
                                </p>
                            </div>

                            <div class="text-center mt-4">
                                <button type="submit" class="btn btn-primary px-5">Update</button>
                                <a href="AssignmentMasterList.py" class="btn btn-secondary px-5">Cancel</a>
                            </div>

                        </form>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
""")

import footer
