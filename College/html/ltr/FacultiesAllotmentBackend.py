#!C:/Python310/python.exe
import cgi
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")
import mysql.connector
import header

# Database Connection
mydb = mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor()

# Get form data
form = cgi.FieldStorage()
firstname = form.getvalue("FirstName")
middlename = form.getvalue("MiddleName")
lastname = form.getvalue("LastName")
yearname = form.getvalue("YearName")
divisionname = form.getvalue("DivisionName")
examtype = form.getvalue("ExamType")
subjectname = form.getvalue("SubjectName")
classteacher = form.getvalue("ClassTeacher") or "No"  # default if none selected

# Validate mandatory fields
if not (firstname and lastname and yearname and divisionname and examtype and subjectname):
    print("<script>alert('Please fill all required fields.');window.location.href='FacultiesAllotment.py';</script>")
else:
    # Insert data
    sql = """INSERT INTO facultiesallotment
             (FirstName, MiddleName, LastName, YearName, DivisionName, ExamType, SubjectName, ClassTeacher)
             VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""
    val = (firstname, middlename, lastname, yearname, divisionname, examtype, subjectname, classteacher)

    try:
        mycursor.execute(sql, val)
        mydb.commit()
        print("<script>alert('Faculty Allotment Added Successfully!');window.location.href='FacultiesAllotmentList.py';</script>")
    except Exception as e:
        print(f"<script>alert('Error: {str(e)}');window.location.href='FacultiesAllotment.py';</script>")

import footer
