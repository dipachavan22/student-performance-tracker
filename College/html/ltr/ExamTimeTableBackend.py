#!C:/Python310/python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()

print("Content-Type:text/html\n")

form = cgi.FieldStorage()

SelectDepartmentName = form.getvalue("SelectDepartmentName")
SelectSemesterName = form.getvalue("SelectSemesterName")

mydb = mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled="True",
    use_pure="True"
)
mycursor = mydb.cursor()

try:
    sql = """INSERT INTO examtimetable (SelectDepartmentName, SelectSemesterName)
             VALUES (%s, %s)"""
    val = (SelectDepartmentName, SelectSemesterName)
    mycursor.execute(sql, val)
    mydb.commit()

    print("<script>alert('Exam Timetable Added Successfully!');window.location.href='ExamTimeTableList.py';</script>")

except Exception as e:
    print(f"<script>alert('Error: {str(e)}');window.location.href='ExamTimeTable.py';</script>")
