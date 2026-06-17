#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import os
cgitb.enable()
print("Content-Type:text/html\n")
import FacultyHeader

form = cgi.FieldStorage()
paper_id = form.getvalue("id")

if not paper_id:
    print("<h3 style='color:red;'>Error: No ID provided!</h3>")
    exit()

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
# Fetch file name to delete from server
# ----------------------------
mycursor.execute("SELECT TestPaperImage FROM examquestionpaper WHERE id=%s", (paper_id,))
result = mycursor.fetchone()
if result and result[0]:
    file_name = result[0]
    file_path = f"exam_paper_uploads/{file_name}"
    if os.path.exists(file_path):
        os.remove(file_path)  # delete file from server

# ----------------------------
# Delete record from database
# ----------------------------
try:
    mycursor.execute("DELETE FROM examquestionpaper WHERE id=%s", (paper_id,))
    mydb.commit()
    print(f"""
    <script>
        alert('Exam Question Paper Deleted Successfully!');
        window.location.href='ExamQuestionPaperList.py';
    </script>
    """)
except Exception as e:
    print(f"<h3 style='color:red;'>Error: {e}</h3>")
    mydb.rollback()

mycursor.close()
mydb.close()
