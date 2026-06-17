#!C:/Python310/python.exe
# -*- coding: utf-8 -*-

import cgi
import cgitb
import mysql.connector
import traceback

# Enable detailed CGI errors in the browser
cgitb.enable()

# Always start with Content-Type
print("Content-Type: text/html; charset=utf-8\n")

# -----------------------------
# Get form data safely
# -----------------------------
form = cgi.FieldStorage()
StudentName = form.getvalue("StudentName", "").strip()
Department = form.getvalue("Department", "").strip()
Year = form.getvalue("Year", "").strip()
Semester = form.getvalue("Semester", "").strip()
Division = form.getvalue("Division", "").strip()
Subject = form.getvalue("Subject", "").strip()
AttendanceDate = form.getvalue("AttendanceDate", "").strip()
AbsentRollNo = form.getvalue("AbsentRollNo", "").strip()  # optional

# -----------------------------
# Validate required fields
# -----------------------------
if not (StudentName and Department and Year and Semester and Division and Subject and AttendanceDate):
    print("""
        <h3 style='color:red;text-align:center;'>Error: All fields except Absent Roll No are required!</h3>
        <p style='text-align:center;'><a href='StudentPracticalAttendance.py'>Go Back</a></p>
    """)
else:
    # -----------------------------
    # Connect to database safely
    # -----------------------------
    try:
                # Connect to DB
        # -----------------------------
        mydb = mysql.connector.connect(
            host="localhost",
            user="",
            password="",
            database="college",
            ssl_disabled=True,
            use_pure=True
        )
        mycursor = mydb.cursor(dictionary=True)

        sql = """
            INSERT INTO studentlectureattendance
            (StudentName, Department, Year, Semester, Division, Subject, AttendanceDate, AbsentRollNo)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        val = (StudentName, Department, Year, Semester, Division, Subject, AttendanceDate, AbsentRollNo)
        mycursor.execute(sql, val)
        mydb.commit()

        # Success message and redirect
        print("""
            <script>
                alert('Attendance saved successfully!');
                window.location.href='StudentLectureAttendanceList.py';
            </script>
        """)

    except mysql.connector.Error:
        print("<h3 style='color:red;text-align:center;'>Database Error:</h3>")
        print(f"<pre>{traceback.format_exc()}</pre>")

    except Exception:
        print("<h3 style='color:red;text-align:center;'>Unexpected Error:</h3>")
        print(f"<pre>{traceback.format_exc()}</pre>")

    finally:
        if 'mycursor' in locals():
            mycursor.close()
        if 'mydb' in locals() and mydb.is_connected():
            mydb.close()
