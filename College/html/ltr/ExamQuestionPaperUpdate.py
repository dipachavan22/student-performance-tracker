#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import os
import mysql.connector
cgitb.enable()
print("Content-Type:text/html\n")
import header

form = cgi.FieldStorage()

# ----------------------------
# Get form data
# ----------------------------
paper_id = form.getvalue("id")
DepartmentName = form.getvalue("SelectDepartmentName")
SemesterName = form.getvalue("SelectSemesterName")
ExamType = form.getvalue("SelectExamType")
Division = form.getvalue("SelectDivision")
Subject = form.getvalue("SelectSubject")
ExamDate = form.getvalue("ExamDate")
ExamPaperTotalMark = form.getvalue("ExamPaperTotalMark")

# Safe fileitem check
fileitem = form["TestPaperImage"] if "TestPaperImage" in form else None

# ----------------------------
# File upload setup
# ----------------------------
upload_dir = "exam_paper_uploads"
if not os.path.exists(upload_dir):
    os.makedirs(upload_dir)

filename = None
# Safe check to avoid TypeError
if fileitem is not None and getattr(fileitem, 'filename', None):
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
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor()

# ----------------------------
# Prepare query
# ----------------------------
if filename:
    query = """
        UPDATE examquestionpaper 
        SET DepartmentName=%s, SemesterName=%s, ExamType=%s, Division=%s, Subject=%s, ExamDate=%s, ExamPaperTotalMark=%s, TestPaperImage=%s
        WHERE id=%s
    """
    values = (DepartmentName, SemesterName, ExamType, Division, Subject, ExamDate, ExamPaperTotalMark, filename, paper_id)
else:
    query = """
        UPDATE examquestionpaper 
        SET DepartmentName=%s, SemesterName=%s, ExamType=%s, Division=%s, Subject=%s, ExamDate=%s, ExamPaperTotalMark=%s
        WHERE id=%s
    """
    values = (DepartmentName, SemesterName, ExamType, Division, Subject, ExamDate, ExamPaperTotalMark, paper_id)

# ----------------------------
# Execute query
# ----------------------------
try:
    mycursor.execute(query, values)
    mydb.commit()
    print("""
    <script>
        alert('Exam Question Paper Updated Successfully!');
        window.location.href='ExamQuestionPaperList.py';
    </script>
    """)
except Exception as e:
    print(f"<h3 style='color:red;'>Error: {e}</h3>")
    mydb.rollback()

mycursor.close()
mydb.close()
