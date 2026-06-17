#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import os
import shutil

cgitb.enable()
print("Content-Type:text/html; charset=utf-8\n")

form = cgi.FieldStorage()
faculty_id = form.getvalue("id")
if not faculty_id:
    print("<h3>Error: Missing Faculty ID</h3>")
    exit()

# DB
mydb = mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor(buffered=True)

# Delete DB record
mycursor.execute("DELETE FROM addfaculties WHERE id=%s", (faculty_id,))
mydb.commit()
mycursor.close()
mydb.close()

# Delete photo folder
upload_dir = f"C:/xampp/htdocs/College/html/ltr/upload/faculty/{faculty_id}"
if os.path.exists(upload_dir):
    shutil.rmtree(upload_dir)

print("""
<script>
alert('Faculty deleted successfully!');
window.location.href='FacultyList.py';
</script>
""")
