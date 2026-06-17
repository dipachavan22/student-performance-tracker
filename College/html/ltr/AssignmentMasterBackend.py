#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import os
cgitb.enable()
print("Content-Type:text/html\n")

form = cgi.FieldStorage()

# Get form data
DepartmentName = form.getvalue("SelectDepartmentName")
Year = form.getvalue("SelectYear")
SemesterName = form.getvalue("SelectSemesterName")
Division = form.getvalue("SelectDivision")
ExamType = form.getvalue("SelectExamType")
Subject = form.getvalue("SelectSubject")
fileitem = form['AssignmentImage']

# Folder to store uploaded files
upload_dir = "assignment_uploads"
if not os.path.exists(upload_dir):
    os.makedirs(upload_dir)

# Save uploaded file
if fileitem.filename:
    filename = os.path.basename(fileitem.filename)
    filepath = os.path.join(upload_dir, filename)
    with open(filepath, 'wb') as f:
        f.write(fileitem.file.read())
else:
    filename = ""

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

# Insert data into assignmentmaster table
query = """
    INSERT INTO assignmentmaster
    (DepartmentName, Year, SemesterName, Division, ExamType, Subject, AssignmentImage)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
"""
values = (DepartmentName, Year, SemesterName, Division, ExamType, Subject, filename)

try:
    mycursor.execute(query, values)
    mydb.commit()
    print("""
    <script>
        alert('Assignment Added Successfully!');
        window.location.href='AssignmentMasterList.py';
    </script>
    """)
except Exception as e:
    print(f"<p style='color:red;'>Error: {e}</p>")
    mydb.rollback()

mycursor.close()
mydb.close()
