#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import sys
import html

cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')  # Support UTF-8 output

print("Content-Type:text/html\n")

# -----------------------------
# Get form data
# -----------------------------
form = cgi.FieldStorage()
StudentName = form.getvalue("StudentName")
Department = form.getvalue("Department")
Year = form.getvalue("Year")
Semester = form.getvalue("Semester")
Division = form.getvalue("Division")
Subject = form.getvalue("Subject")
AttendanceDate = form.getvalue("AttendanceDate")
AbsentRollNo = form.getvalue("AbsentRollNo") or ""

# -----------------------------
# Database operation
# -----------------------------
try:
    mydb = mysql.connector.connect(
        host="localhost",
        port="3306",
        user="",
        password="",
        database="college",  # Change to your DB name
        ssl_disabled=True,
        use_pure=True
    )
    mycursor = mydb.cursor()

    sql = """INSERT INTO studentpracticalattendance
                    (StudentName, Department, Year, Semester, Division, Subject, AttendanceDate, AbsentRollNo)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""
    val = (StudentName, Department, Year, Semester, Division, Subject, AttendanceDate, AbsentRollNo)
    mycursor.execute(sql, val)
    mydb.commit()

    print(f"""
    <script>
        alert("Student Attendaces added successfully!");
        location.href="StudentPracticalAttendanceList.py";  // Redirect to your list page
    </script>
    """)
    
except mysql.connector.Error as err:
    print(f"""
    <script>
        alert("Database Error: {html.escape(str(err))}");
        location.href="StudentPracticalAttendace.py";
    </script>
    """)
finally:
    if mycursor:
        mycursor.close()
    if mydb:
        mydb.close()

