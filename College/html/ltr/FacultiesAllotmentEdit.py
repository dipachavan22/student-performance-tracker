#!C:/Python310/python.exe
import cgi
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")

import mysql.connector
import HODHeader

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

form = cgi.FieldStorage()
record_id = form.getvalue("id")

if not record_id:
    print("<script>alert('No ID provided!');window.location.href='FacultiesAllotmentList.py';</script>")
    import footer
    exit()

# If form submitted, update record
if form.getvalue("submit"):
    firstname = form.getvalue("FirstName")
    middlename = form.getvalue("MiddleName")
    lastname = form.getvalue("LastName")
    yearname = form.getvalue("YearName")
    divisionname = form.getvalue("DivisionName")
    examtype = form.getvalue("ExamType")
    subjectname = form.getvalue("SubjectName")
    classteacher = form.getvalue("ClassTeacher") or "No"

    try:
        sql = """UPDATE facultiesallotment SET 
                    FirstName=%s, MiddleName=%s, LastName=%s,
                    YearName=%s, DivisionName=%s, ExamType=%s,
                    SubjectName=%s, ClassTeacher=%s
                 WHERE id=%s"""
        val = (firstname, middlename, lastname, yearname, divisionname, examtype, subjectname, classteacher, record_id)
        mycursor.execute(sql, val)
        mydb.commit()
        print("<script>alert('Record updated successfully!');window.location.href='FacultiesAllotmentList.py';</script>")
    except Exception as e:
        print(f"<script>alert('Error: {str(e)}');window.location.href='FacultiesAllotmentEdit.py?id={record_id}';</script>")
    import footer
    exit()

# Fetch current record
mycursor.execute("SELECT FirstName, MiddleName, LastName, YearName, DivisionName, ExamType, SubjectName, ClassTeacher FROM facultiesallotment WHERE id=%s", (record_id,))
record = mycursor.fetchone()
if not record:
    print("<script>alert('Record not found!');window.location.href='FacultiesAllotmentList.py';</script>")
    import footer
    exit()

# Fetch dropdown data
mycursor.execute("SELECT YearName FROM yearmaster")
years = mycursor.fetchall()

mycursor.execute("SELECT DivisionName FROM divisionmaster")
divisions = mycursor.fetchall()

mycursor.execute("SELECT ExamType FROM examtypemaster")
examtypes = mycursor.fetchall()

mycursor.execute("SELECT SubjectName FROM addsubject")
subjects = mycursor.fetchall()

# HTML form with prefilled values
print(f"""
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-5 align-self-center">
                <h4 class="page-title">Edit Faculty Allotment</h4>
                <nav aria-label="breadcrumb">
                    <ol class="breadcrumb">
                        <li class="breadcrumb-item"><a href="index.py">Home</a></li>
                        <li class="breadcrumb-item"><a href="FacultiesAllotmentList.py">Allotment List</a></li>
                        <li class="breadcrumb-item active" aria-current="page">Edit</li>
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
                        <h4 class="card-title">Edit Faculty Allotment</h4>
                        <form class="m-t-30" method="post" action="FacultiesAllotmentUpdate.py?id={record_id}">
                            <div class="form-group">
                                <label for="FirstName">First Name</label>
                                <input type="text" class="form-control" id="FirstName" name="FirstName" value="{record[0]}" required>
                            </div>
                            <div class="form-group">
                                <label for="MiddleName">Middle Name</label>
                                <input type="text" class="form-control" id="MiddleName" name="MiddleName" value="{record[1]}">
                            </div>
                            <div class="form-group">
                                <label for="LastName">Last Name</label>
                                <input type="text" class="form-control" id="LastName" name="LastName" value="{record[2]}" required>
                            </div>
                            <div class="form-group">
                                <label for="YearName">Select Year</label>
                                <select class="form-control" id="YearName" name="YearName" required>
                                    <option value="">-- Select Year --</option>
""")

for year in years:
    selected = "selected" if year[0] == record[3] else ""
    print(f'<option value="{year[0]}" {selected}>{year[0]}</option>')

print("""</select></div>
<div class="form-group">
    <label for="DivisionName">Select Division</label>
    <select class="form-control" id="DivisionName" name="DivisionName" required>
        <option value="">-- Select Division --</option>
""")
for div in divisions:
    selected = "selected" if div[0] == record[4] else ""
    print(f'<option value="{div[0]}" {selected}>{div[0]}</option>')

print("""</select></div>
<div class="form-group">
    <label for="ExamType">Select Exam Type</label>
    <select class="form-control" id="ExamType" name="ExamType" required>
        <option value="">-- Select Exam Type --</option>
""")
for exam in examtypes:
    selected = "selected" if exam[0] == record[5] else ""
    print(f'<option value="{exam[0]}" {selected}>{exam[0]}</option>')

print("""</select></div>
<div class="form-group">
    <label for="SubjectName">Select Subject</label>
    <select class="form-control" id="SubjectName" name="SubjectName" required>
        <option value="">-- Select Subject --</option>
""")
for sub in subjects:
    selected = "selected" if sub[0] == record[6] else ""
    print(f'<option value="{sub[0]}" {selected}>{sub[0]}</option>')

# Radio buttons for Class Teacher
print(f"""
</select></div>
<div class="form-group">
    <label>Class Teacher</label><br>
    <div class="form-check form-check-inline">
        <input class="form-check-input" type="radio" name="ClassTeacher" id="Yes" value="Yes" {'checked' if record[7]=='Yes' else ''} required>
        <label class="form-check-label" for="Yes">Yes</label>
    </div>
    <div class="form-check form-check-inline">
        <input class="form-check-input" type="radio" name="ClassTeacher" id="No" value="No" {'checked' if record[7]=='No' else ''}>
        <label class="form-check-label" for="No">No</label>
    </div>
</div>
<button type="submit" name="submit" class="btn btn-primary">Update</button>
</form>
</div></div></div></div></div>
""")

import footer
