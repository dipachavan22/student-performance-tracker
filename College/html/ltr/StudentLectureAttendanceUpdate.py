#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import sys
import traceback

# -----------------------------
# Enable full CGI debugging
# -----------------------------
cgitb.enable(display=True)
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type: text/html; charset=utf-8\n")

try:
    # -----------------------------
    # Get form data
    # -----------------------------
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

    if not id:
        raise ValueError("Invalid record selected! ID is missing.")

    # -----------------------------
    # Connect to database
    # -----------------------------
    mydb = mysql.connector.connect(
        host="localhost",
        user="",
        password="",
        database="college",
        ssl_disabled=True,
        use_pure=True
    )
    mycursor = mydb.cursor()

    # -----------------------------
    # Update record
    # -----------------------------
    sql = """
    UPDATE studentlectureattendance
    SET StudentName=%s,
        Department=%s,
        Year=%s,
        Semester=%s,
        Division=%s,
        Subject=%s,
        AttendanceDate=%s,
        AbsentRollNo=%s
    WHERE id=%s
    """
    val = (StudentName, Department, Year, Semester, Division, Subject, AttendanceDate, AbsentRollNo, id)
    mycursor.execute(sql, val)
    mydb.commit()

    print("<script>alert('Attendance record updated successfully!');window.location.href='StudentLectureAttendanceList.py';</script>")

except Exception as e:
    # -----------------------------
    # Show full traceback in browser
    # -----------------------------
    print("<h2 style='color:red;'>An error occurred while updating attendance:</h2>")
    print(f"<pre>{traceback.format_exc()}</pre>")

finally:
    # -----------------------------
    # Cleanup
    # -----------------------------
    if 'mycursor' in locals():
        mycursor.close()
    if 'mydb' in locals() and mydb.is_connected():
        mydb.close()
