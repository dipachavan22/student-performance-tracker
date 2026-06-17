#!C:/Python310/python.exe
import cgi      # html support
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")
import HODHeader
# Database connection
import mysql.connector
mydb=mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled="True",
    use_pure="True"
)
mycursor = mydb.cursor()
# Fetch department names
mycursor.execute("SELECT DepartmentName FROM departmentmaster")
departments = mycursor.fetchall()

# Fetch year names
mycursor.execute("SELECT YearName FROM yearmaster")
years = mycursor.fetchall()

# Fetch semester names
mycursor.execute("SELECT SemesterName FROM semestermaster")
semesters = mycursor.fetchall()

# Fetch exam types
mycursor.execute("SELECT ExamType FROM examtypemaster")
examtypes = mycursor.fetchall()

# Fetch divisions
mycursor.execute("SELECT DivisionName FROM divisionmaster")
divisions = mycursor.fetchall()

# ✅ NEW: Fetch Subjects from addsubject table
mycursor.execute("SELECT SubjectName FROM addsubject ORDER BY SubjectName ASC")
subjects = mycursor.fetchall()

print("""
<!-- Page wrapper  -->
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-5 align-self-center">
                <h4 class="page-title">Subject Master Form</h4>
                <div class="d-flex align-items-center">
                    <nav aria-label="breadcrumb">
                        <ol class="breadcrumb">
                            <li class="breadcrumb-item"><a href="index.py">Home</a></li>
                            <li class="breadcrumb-item active" aria-current="page">Subject Master</li>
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
                        <h4 class="card-title">Add Subject</h4>
                        <h6 class="card-subtitle">Select details and enter subject name</h6>

                        <form class="m-t-30" action="SubjectMasterBackend.py" method="post">
""")

# Department dropdown
print("""
    <div class="form-group">
        <label for="DepartmentName">Select Department</label>
        <select class="form-control" id="DepartmentName" name="DepartmentName" required>
            <option value="">-- Select Department --</option>
""")
for dept in departments:
    print(f"<option value='{dept[0]}'>{dept[0]}</option>")
print("</select></div>")

# Year dropdown
print("""
    <div class="form-group">
        <label for="YearName">Select Year</label>
        <select class="form-control" id="YearName" name="YearName" required>
            <option value="">-- Select Year --</option>
""")
for year in years:
    print(f"<option value='{year[0]}'>{year[0]}</option>")
print("</select></div>")

# Semester dropdown
print("""
    <div class="form-group">
        <label for="SemesterName">Select Semester</label>
        <select class="form-control" id="SemesterName" name="SemesterName" required>
            <option value="">-- Select Semester --</option>
""")
for sem in semesters:
    print(f"<option value='{sem[0]}'>{sem[0]}</option>")
print("</select></div>")

# Exam type dropdown
print("""
    <div class="form-group">
        <label for="ExamType">Select Exam Type</label>
        <select class="form-control" id="ExamType" name="ExamType" required>
            <option value="">-- Select Exam Type --</option>
""")
for exam in examtypes:
    print(f"<option value='{exam[0]}'>{exam[0]}</option>")
print("</select></div>")

# Division dropdown
print("""
    <div class="form-group">
        <label for="DivisionName">Select Division</label>
        <select class="form-control" id="DivisionName" name="DivisionName" required>
            <option value="">-- Select Division --</option>
""")
for div in divisions:
    print(f"<option value='{div[0]}'>{div[0]}</option>")
print("</select></div>")

# ✅ ---------------- Subject Dropdown ----------------
print("""
<div class="form-group">
    <label for="SubjectName">Select Subject Name</label>
    <select class="form-control" id="SubjectName" name="SubjectName" required>
        <option value="">-- Select Subject --</option>
""")
for subj in subjects:
    print(f"<option value='{subj[0]}'>{subj[0]}</option>")
print("</select></div>")

# Subject name input
print("""
    
    <button type="submit" class="btn btn-primary">Submit</button>
</form>
</div>
</div>
</div>
</div>
</div>
""")
import footer
