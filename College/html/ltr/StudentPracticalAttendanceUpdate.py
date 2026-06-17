#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import sys
import header

# Enable CGI debugging
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

form = cgi.FieldStorage()

id = form.getvalue("id")
StudentName = form.getvalue("StudentName")
Department = form.getvalue("Department")
Year = form.getvalue("Year")
Semester = form.getvalue("Semester")
Division = form.getvalue("Division")
Subject = form.getvalue("Subject")
AttendanceDate = form.getvalue("AttendanceDate")
AbsentRollNo = form.getvalue("AbsentRollNo") or ""

try:
    mydb = mysql.connector.connect(
        host="localhost",
        user="",
        password="",
        database="college",
        ssl_disabled=True,
        use_pure=True
    )
    mycursor = mydb.cursor(dictionary=True)

    sql = """UPDATE studentpracticalattendance
             SET StudentName=%s, Department=%s, Year=%s, Semester=%s, Division=%s,
                 Subject=%s, AttendanceDate=%s, AbsentRollNo=%s
             WHERE id=%s"""
    val = (StudentName, Department, Year, Semester, Division, Subject, AttendanceDate, AbsentRollNo, id)
    mycursor.execute(sql, val)
    mydb.commit()
    print("<script>alert('Attendance updated successfully!');window.location.href='StudentPracticalAttendanceList.py';</script>")

except Exception as e:
    print(f"<h3 style='color:red;text-align:center;'>Error: {e}</h3>")

finally:
    mycursor.close()
    mydb.close()
