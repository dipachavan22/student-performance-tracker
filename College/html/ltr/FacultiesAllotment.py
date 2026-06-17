#!C:/Python310/python.exe
import cgi
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")
import HODHeader
import mysql.connector

# Database connection
mydb = mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor()

# Fetch dropdown data
mycursor.execute("SELECT YearName FROM yearmaster")
years = mycursor.fetchall()

mycursor.execute("SELECT DivisionName FROM divisionmaster")
divisions = mycursor.fetchall()

mycursor.execute("SELECT ExamType FROM examtypemaster")
examtypes = mycursor.fetchall()

mycursor.execute("SELECT SubjectName FROM addsubject")
subjects = mycursor.fetchall()

# HTML Page
print("""
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-5 align-self-center">
                <h4 class="page-title">Faculties Allotment Form</h4>
                <nav aria-label="breadcrumb">
                    <ol class="breadcrumb">
                        <li class="breadcrumb-item"><a href="index.py">Home</a></li>
                        <li class="breadcrumb-item active" aria-current="page">Faculties Allotment</li>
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
                        <h4 class="card-title">Add Faculties Allotment</h4>
                        <h6 class="card-subtitle">Fill all details below</h6>
                        <form class="m-t-30" action="FacultiesAllotmentBackend.py" method="post">
""")

# First Name
print("""
<div class="form-group">
    <label for="FirstName">First Name</label>
    <input type="text" class="form-control" id="FirstName" name="FirstName" placeholder="Enter First Name" required>
</div>
""")

# Middle Name
print("""
<div class="form-group">
    <label for="MiddleName">Middle Name</label>
    <input type="text" class="form-control" id="MiddleName" name="MiddleName" placeholder="Enter Middle Name">
</div>
""")

# Last Name
print("""
<div class="form-group">
    <label for="LastName">Last Name</label>
    <input type="text" class="form-control" id="LastName" name="LastName" placeholder="Enter Last Name" required>
</div>
""")

# Year dropdown
print('<div class="form-group"><label for="YearName">Select Year</label><select class="form-control" id="YearName" name="YearName" required>')
print('<option value="">-- Select Year --</option>')
for year in years:
    print(f"<option value='{year[0]}'>{year[0]}</option>")
print("</select></div>")

# Division dropdown
print('<div class="form-group"><label for="DivisionName">Select Division</label><select class="form-control" id="DivisionName" name="DivisionName" required>')
print('<option value="">-- Select Division --</option>')
for div in divisions:
    print(f"<option value='{div[0]}'>{div[0]}</option>")
print("</select></div>")

# Exam Type dropdown
print('<div class="form-group"><label for="ExamType">Select Exam Type</label><select class="form-control" id="ExamType" name="ExamType" required>')
print('<option value="">-- Select Exam Type --</option>')
for exam in examtypes:
    print(f"<option value='{exam[0]}'>{exam[0]}</option>")
print("</select></div>")

# Subject dropdown
print('<div class="form-group"><label for="SubjectName">Select Subject</label><select class="form-control" id="SubjectName" name="SubjectName" required>')
print('<option value="">-- Select Subject --</option>')
for sub in subjects:
    print(f"<option value='{sub[0]}'>{sub[0]}</option>")
print("</select></div>")

# Class Teacher Radio Buttons
print("""
<div class="form-group">
    <label>Class Teacher</label><br>
    <div class="form-check form-check-inline">
        <input class="form-check-input" type="radio" name="ClassTeacher" id="Yes" value="Yes" required>
        <label class="form-check-label" for="Yes">Yes</label>
    </div>
    <div class="form-check form-check-inline">
        <input class="form-check-input" type="radio" name="ClassTeacher" id="No" value="No">
        <label class="form-check-label" for="No">No</label>
    </div>
</div>
<button type="submit" class="btn btn-primary">Submit</button>
</form>
</div></div></div></div></div>
""")

import footer
