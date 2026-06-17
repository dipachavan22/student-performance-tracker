#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import os
import shutil

cgitb.enable()
print("Content-Type:text/html\n")

# Get ID from URL
form = cgi.FieldStorage()
id = form.getvalue("id")

if not id:
    print("<h3>Error: Missing college ID.</h3>")
    exit()

# Database
mydb = mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",  # change to your DB
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor()

# Get logo name before deleting
mycursor.execute("SELECT CollegeLogoImage FROM collegemaster WHERE id=%s", (id,))
row = mycursor.fetchone()

# Delete record
mycursor.execute("DELETE FROM collegemaster WHERE id=%s", (id,))
mydb.commit()

# Delete folder if exists
upload_dir = f"C:/xampp/htdocs/College/html/ltr/upload/college/{id}"
if os.path.exists(upload_dir):
    shutil.rmtree(upload_dir)

mycursor.close()
mydb.close()

# Redirect
print("""
<script>
alert('College deleted successfully!');
location.href='CollegeList.py';
</script>
""")
