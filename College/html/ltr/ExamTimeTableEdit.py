#!C:/Python310/python.exe
import cgi
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")
import FacultyHeader

form = cgi.FieldStorage()
id = form.getvalue("id")

if not id:
    print("<script>alert('Invalid Request: ID missing!');window.location.href='ExamTimeTableList.py';</script>")
    exit()

import mysql.connector
mydb = mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor()

query = f"SELECT * FROM examtimetable WHERE id={id}"
mycursor.execute(query)
myresult = mycursor.fetchone()

if not myresult:
    print("<script>alert('No Record Found for this ID!');window.location.href='ExamTimeTableList.py';</script>")
    exit()

# Department dropdown
mycursor.execute("SELECT DepartmentName FROM departmentmaster")
departments = mycursor.fetchall()

# Semester dropdown
mycursor.execute("SELECT SemesterName FROM semestermaster")
semesters = mycursor.fetchall()

print(f"""
<!-- Page wrapper  -->
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-5 align-self-center">
                <h4 class="page-title">Exam TimeTable Edit</h4>
                <div class="d-flex align-items-center">
                    <nav aria-label="breadcrumb">
                        <ol class="breadcrumb">
                            <li class="breadcrumb-item"><a href="index.py">Home</a></li>
                            <li class="breadcrumb-item active" aria-current="page">Exam TimeTable</li>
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
                        <h4 class="card-title">Edit Exam TimeTable</h4>
                        <form class="m-t-30" action="ExamTimeTableUpdate.py" method="post">
                            
                            <div class="form-group">
                                <label for="id">Sr.No</label>
                                <input type="text" class="form-control" id="id" name="id" value="{myresult[0]}" readonly>
                            </div>

                            <div class="form-group">
                                <label for="SelectDepartmentName">Select Department Name</label>
                                <select class="form-control" id="SelectDepartmentName" name="SelectDepartmentName" required>
                                    <option value="">-- Select Department --</option>""")

for dept in departments:
    selected = "selected" if myresult[1] == dept[0] else ""
    print(f"<option value='{dept[0]}' {selected}>{dept[0]}</option>")

print("""
                                </select>
                            </div>

                            <div class="form-group">
                                <label for="SelectSemesterName">Select Semester Name</label>
                                <select class="form-control" id="SelectSemesterName" name="SelectSemesterName" required>
                                    <option value="">-- Select Semester --</option>""")

for sem in semesters:
    selected = "selected" if myresult[2] == sem[0] else ""
    print(f"<option value='{sem[0]}' {selected}>{sem[0]}</option>")

print(f"""
                                </select>
                            </div>

                            <button type="submit" class="btn btn-primary">Update</button>
                        </form>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
""")

import footer
