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
    ssl_disabled="True",
    use_pure="True"
)
mycursor = mydb.cursor()

# Get form data and record id
form = cgi.FieldStorage()
record_id = form.getvalue("id")

firstname = form.getvalue("FirstName")
middlename = form.getvalue("MiddleName")
lastname = form.getvalue("LastName")
yearname = form.getvalue("YearName")
divisionname = form.getvalue("DivisionName")
examtype = form.getvalue("ExamType")
subjectname = form.getvalue("SubjectName")
classteacher = form.getvalue("ClassTeacher") or "No"

# Validation
if not (record_id and firstname and lastname and yearname and divisionname and examtype and subjectname):
    print("<script>alert('Please fill all required fields!');window.location.href='FacultiesAllotmentEdit.py?id={0}';</script>".format(record_id))
else:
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
        print("<script>alert('Error: {0}');window.location.href='FacultiesAllotmentEdit.py?id={1}';</script>".format(str(e), record_id))

import footer
