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
assignment_id = form.getvalue("id")
DepartmentName = form.getvalue("SelectDepartmentName")
Year = form.getvalue("SelectYear")
SemesterName = form.getvalue("SelectSemesterName")
Division = form.getvalue("SelectDivision")
ExamType = form.getvalue("SelectExamType")
Subject = form.getvalue("SelectSubject")
fileitem = form["AssignmentImage"] if "AssignmentImage" in form else None

# ----------------------------
# File upload setup
# ----------------------------
upload_dir = "assignment_uploads"
if not os.path.exists(upload_dir):
    os.makedirs(upload_dir)

filename = None
# ✅ FIXED LINE BELOW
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
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor()

# ----------------------------
# Prepare update query
# ----------------------------
if filename:
    # New file uploaded
    query = """
        UPDATE assignmentmaster 
        SET DepartmentName=%s, Year=%s, SemesterName=%s, Division=%s, ExamType=%s, Subject=%s, AssignmentImage=%s
        WHERE id=%s
    """
    values = (DepartmentName, Year, SemesterName, Division, ExamType, Subject, filename, assignment_id)
else:
    # Keep old image
    query = """
        UPDATE assignmentmaster 
        SET DepartmentName=%s, Year=%s, SemesterName=%s, Division=%s, ExamType=%s, Subject=%s
        WHERE id=%s
    """
    values = (DepartmentName, Year, SemesterName, Division, ExamType, Subject, assignment_id)

# ----------------------------
# Execute update
# ----------------------------
try:
    mycursor.execute(query, values)
    mydb.commit()
    print("""
    <script>
        alert('Assignment Updated Successfully!');
        window.location.href='AssignmentMasterList.py';
    </script>
    """)
except Exception as e:
    print(f"<h3 style='color:red;'>Error: {e}</h3>")
    mydb.rollback()

# ----------------------------
# Close connections
# ----------------------------
mycursor.close()
mydb.close()
