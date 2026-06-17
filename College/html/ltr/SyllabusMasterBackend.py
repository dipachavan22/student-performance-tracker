#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import os

cgitb.enable()
print("Content-Type:text/html\n")

form = cgi.FieldStorage()

# ----------------------------
# Get form values
# ----------------------------
DepartmentName = form.getvalue("SelectDepartmentName")
YearName = form.getvalue("SelectYear")
SemesterName = form.getvalue("SelectSemesterName")
DivisionName = form.getvalue("SelectDivision")
SubjectName = form.getvalue("SelectSubject")

# ----------------------------
# Handle file upload
# ----------------------------
if "SyllabusImage" not in form:
    print("<script>alert('Error: No syllabus file uploaded!');history.back();</script>")
    exit()

fi = form["SyllabusImage"]

# Extract extension and validate file type
_, ext = os.path.splitext(fi.filename)
ext = ext.lower()

# Allow only images or PDF (if required)
if ext not in ['.jpg', '.jpeg', '.png', '.gif', '.pdf']:
    print(f"<script>alert('Invalid file type {ext}! Only images or PDF allowed.');history.back();</script>")
    exit()

# Generate new file name
uploadFileName = f"syllabus_{DepartmentName}_{SubjectName}{ext}"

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
# Create table if not exists
# ----------------------------
mycursor.execute("""
CREATE TABLE IF NOT EXISTS syllabusmaster (
    id INT AUTO_INCREMENT PRIMARY KEY,
    DepartmentName VARCHAR(100),
    YearName VARCHAR(100),
    SemesterName VARCHAR(100),
    DivisionName VARCHAR(100),
    SubjectName VARCHAR(100),
    SyllabusImage VARCHAR(255)
)
""")

# ----------------------------
# Insert into syllabusmaster table
# ----------------------------
query = """
INSERT INTO syllabusmaster (DepartmentName, YearName, SemesterName, DivisionName, SubjectName, SyllabusImage)
VALUES (%s, %s, %s, %s, %s, %s)
"""
values = (DepartmentName, YearName, SemesterName, DivisionName, SubjectName, uploadFileName)
mycursor.execute(query, values)
mydb.commit()

# Get inserted ID
syllabus_id = mycursor.lastrowid

# ----------------------------
# Create upload folder and save file
# ----------------------------
upload_dir = f"C:/xampp/htdocs/College/html/ltr/upload/syllabus/{syllabus_id}"
os.makedirs(upload_dir, exist_ok=True)

file_path = os.path.join(upload_dir, uploadFileName)
with open(file_path, "wb") as f:
    f.write(fi.file.read())

# ----------------------------
# Redirect after success
# ----------------------------
print(f"""
<script>
alert("Syllabus added successfully!");
location.href="SyllabusMasterList.py";
</script>
""")
