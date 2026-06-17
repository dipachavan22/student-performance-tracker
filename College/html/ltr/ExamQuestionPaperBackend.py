#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import os
import mysql.connector
cgitb.enable()

print("Content-Type:text/html\n")

form = cgi.FieldStorage()

# ----------------------------
# Get form data
# ----------------------------
DepartmentName = form.getvalue("SelectDepartmentName")
SemesterName = form.getvalue("SelectSemesterName")
ExamType = form.getvalue("SelectExamType")
Division = form.getvalue("SelectDivision")
Subject = form.getvalue("SelectSubject")
ExamDate = form.getvalue("ExamDate")
ExamPaperTotalMark = form.getvalue("ExamPaperTotalMark")
fileitem = form["TestPaperImage"] if "TestPaperImage" in form else None

# ----------------------------
# File upload setup
# ----------------------------
upload_dir = "exam_paper_uploads"
if not os.path.exists(upload_dir):
    os.makedirs(upload_dir)

filename = None
if fileitem is not None and fileitem.filename:
    filename = os.path.basename(fileitem.filename)
    filepath = os.path.join(upload_dir, filename)
    with open(filepath, "wb") as f:
        f.write(fileitem.file.read())

# ----------------------------
# Database connection
# ----------------------------
mydb = mysql.connector.connect(
    host="localhost",
    port="3306",
    user="",
    password="",
    database="college",
    ssl_disabled="True",
    use_pure="True"
)
mycursor = mydb.cursor()

# ----------------------------
# Insert into DB
# ----------------------------
try:
    query = """
        INSERT INTO examquestionpaper
        (DepartmentName, SemesterName, ExamType, Division, Subject, ExamDate, ExamPaperTotalMark, TestPaperImage)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """
    values = (DepartmentName, SemesterName, ExamType, Division, Subject, ExamDate, ExamPaperTotalMark, filename)
    mycursor.execute(query, values)
    mydb.commit()

    print("""
    <script>
        alert('Exam Question Paper Added Successfully!');
        window.location.href='ExamQuestionPaperList.py';
    </script>
    """)

except Exception as e:
    print(f"<h3 style='color:red;'>Error: {e}</h3>")
    mydb.rollback()

# ----------------------------
# Close DB connection
# ----------------------------
mycursor.close()
mydb.close()
