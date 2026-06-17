#!C:/Python310/python.exe
import cgi      # html support
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")
form = cgi.FieldStorage()
# print(form)
DepartmentName = form.getvalue("DepartmentName")
# print(DepartmentName)
YearName = form.getvalue("YearName")
# print(YearName)
SemesterName = form.getvalue("SemesterName")
# print(SemesterName)
ExamType = form.getvalue("ExamType")
# print(ExamType)
DivisionName = form.getvalue("DivisionName")
# print(DivisionName)
SubjectName = form.getvalue("SubjectName")
# print(SubjectName)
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
cur = mydb.cursor()

# Insert query
sql = """INSERT INTO subjectmaster 
(DepartmentName, YearName, SemesterName, ExamType, DivisionName, SubjectName) 
VALUES (%s, %s, %s, %s, %s, %s)"""
val = (DepartmentName, YearName, SemesterName, ExamType, DivisionName, SubjectName)
cur.execute(sql, val)
mydb.commit()

print(f"<script>alert('Subject Added Successfully!');location.href='SubjectMasterList.py';</script>")
