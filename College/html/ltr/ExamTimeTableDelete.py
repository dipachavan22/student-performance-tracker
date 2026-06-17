#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector

cgitb.enable()
print("Content-Type:text/html\n")

# Get ID from URL
form = cgi.FieldStorage()
id = form.getvalue("id")

if not id:
    print("<script>alert('Invalid Request!');window.location.href='ExamTimeTableList.py';</script>")
    exit()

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

# Delete record
try:
    sql = "DELETE FROM examtimetable WHERE id = %s"
    val = (id,)
    mycursor.execute(sql, val)
    mydb.commit()

    print("<script>alert('Record Deleted Successfully!');window.location.href='ExamTimeTableList.py';</script>")

except Exception as e:
    print(f"<script>alert('Error: {str(e)}');window.location.href='ExamTimeTableList.py';</script>")
