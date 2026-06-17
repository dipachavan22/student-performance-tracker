#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import sys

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
RollNo = form.getvalue("RollNo")
Subject = form.getvalue("Subject")
ObtainMarks = form.getvalue("ObtainMarks")
TotalMarks = form.getvalue("TotalMarks")
Status = form.getvalue("Status")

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

# ✅ Correct SQL query with proper commas
sql = """UPDATE studentmarks 
         SET StudentName=%s, Department=%s, Year=%s, Semester=%s, Division=%s, RollNo=%s,
             Subject=%s, ObtainMarks=%s, TotalMarks=%s, Status=%s 
         WHERE id=%s"""

val = (StudentName, Department, Year, Semester, Division, RollNo,
       Subject, ObtainMarks, TotalMarks, Status, id)

try:
    mycursor.execute(sql, val)
    mydb.commit()
    print("""
    <script>
        alert('Student Marks Updated Successfully!');
        window.location.href='StudentMarksList.py';
    </script>
    """)
except Exception as e:
    print(f"<h3 style='color:red;'>Error: {e}</h3>")

mycursor.close()
mydb.close()
