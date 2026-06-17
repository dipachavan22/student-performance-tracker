#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
cgitb.enable()
import FacultyHeader
print("Content-Type:text/html\n")

import mysql.connector

# Database Connection
mydb = mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled="True",
    use_pure="True"
)
mycursor = mydb.cursor()

# Fetch dropdown data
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

# HTML Layout
print("""
<!-- ============================================================== -->
<!-- Page wrapper -->
<!-- ============================================================== -->
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-5 align-self-center">
                <h4 class="page-title">Assignment Master</h4>
                <div class="d-flex align-items-center">
                    <nav aria-label="breadcrumb">
                        <ol class="breadcrumb">
                            <li class="breadcrumb-item"><a href="index.py">Home</a></li>
                            <li class="breadcrumb-item active" aria-current="page">Assignment Master</li>
                        </ol>
                    </nav>
                </div>
            </div>
            <div class="col-7 align-self-center">
                <div class="d-flex no-block justify-content-end align-items-center">
                    <div class=""><small>ASSIGNMENT ENTRY</small>
                        <h4 class="text-info m-b-0 font-medium">Add Assignment</h4>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- ============================================================== -->
    <!-- Container fluid -->
    <!-- ============================================================== -->
    <div class="container-fluid">
        <div class="row">
            <div class="col-12">
                <div class="card shadow">
                    <div class="card-body">
                        <h4 class="card-title">Add New Assignment</h4>
                        <h6 class="card-subtitle mb-3 text-muted">Enter assignment details below</h6>

                        <form class="mt-4" action="AssignmentMasterBackend.py" enctype="multipart/form-data" method="post">

                            <!-- Department -->
                            <div class="form-group">
                                <label for="SelectDepartmentName">Select Department Name</label>
                                <select class="form-control" id="SelectDepartmentName" name="SelectDepartmentName" required>
                                    <option value="">-- Select Department --</option>
""")

for dept in departments:
    print(f"<option value='{dept[0]}'>{dept[0]}</option>")

print("""                                </select>
                            </div>
""")

# Year
print("""
                            <div class="form-group">
                                <label for="SelectYear">Select Year</label>
                                <select class="form-control" id="SelectYear" name="SelectYear" required>
                                    <option value="">-- Select Year --</option>
""")
for year in years:
    print(f"<option value='{year[0]}'>{year[0]}</option>")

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
    print(f"<option value='{sem[0]}'>{sem[0]}</option>")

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
    print(f"<option value='{div[0]}'>{div[0]}</option>")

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
    print(f"<option value='{et[0]}'>{et[0]}</option>")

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
    print(f"<option value='{sub[0]}'>{sub[0]}</option>")

print("""                                </select>
                            </div>
""")

# File Upload
print("""
                            <div class="form-group">
                                <label for="AssignmentImage">Upload Assignment File / Image</label>
                                <input type="file" class="form-control" id="AssignmentImage" name="AssignmentImage" required>
                            </div>

                            <div class="text-center mt-4">
                                <button type="submit" class="btn btn-success px-5">Submit</button>
                            </div>

                        </form>
                    </div>
                </div>
            </div>
        </div>
    </div>
""")

import footer
