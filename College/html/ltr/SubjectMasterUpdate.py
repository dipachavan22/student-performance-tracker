#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
cgitb.enable()

print("Content-Type:text/html\n")

form = cgi.FieldStorage()

id = form.getvalue("id")
DepartmentName = form.getvalue("DepartmentName")
YearName = form.getvalue("YearName")
SemesterName = form.getvalue("SemesterName")
ExamType = form.getvalue("ExamType")
DivisionName = form.getvalue("DivisionName")
SubjectName = form.getvalue("SubjectName")

if not id:
    print("<script>alert('Invalid Request: Missing ID');location.href='SubjectMasterList.py';</script>")
    exit()

try:
    mydb = mysql.connector.connect(
        host="localhost",
        user="",
        password="",
        database="college",
        ssl_disabled="True",
        use_pure="True"
    )
    cur = mydb.cursor()

    update_query = """
        UPDATE subjectmaster 
        SET DepartmentName=%s, YearName=%s, SemesterName=%s, ExamType=%s, DivisionName=%s, SubjectName=%s 
        WHERE id=%s
    """
    values = (DepartmentName, YearName, SemesterName, ExamType, DivisionName, SubjectName, id)
    cur.execute(update_query, values)
    mydb.commit()

    print("""
        <script>
            alert(' Subject Updated Successfully!');
            window.location.href='SubjectMasterList.py';
        </script>
    """)

    cur.close()
    mydb.close()

except mysql.connector.Error as err:
    print(f"""
        <script>
            alert(' Database Error: {err}');
            window.location.href='SubjectMasterList.py';
        </script>
    """)
