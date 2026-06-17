#!C:/Python310/python.exe
import cgi
import cgitb
import mysql.connector

cgitb.enable()
print("Content-Type:text/html\n")

form = cgi.FieldStorage()
id = form.getvalue("id")
SelectDepartmentName = form.getvalue("SelectDepartmentName")
SelectSemesterName = form.getvalue("SelectSemesterName")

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

try:
    sql = "UPDATE examtimetable SET SelectDepartmentName=%s, SelectSemesterName=%s WHERE id=%s"
    val = (SelectDepartmentName, SelectSemesterName, id)
    mycursor.execute(sql, val)
    mydb.commit()
    print("<script>alert('Record Updated Successfully!');window.location.href='ExamTimeTableList.py';</script>")
except Exception as e:
    print(f"<script>alert('Error: {str(e)}');window.location.href='ExamTimeTableList.py';</script>")
