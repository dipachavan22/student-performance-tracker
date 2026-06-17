#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import os
cgitb.enable()

print("Content-Type:text/html\n")

form = cgi.FieldStorage()
assignment_id = form.getvalue("id")

if not assignment_id:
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
# Get the current file name
# ----------------------------
mycursor.execute("SELECT AssignmentImage FROM assignmentmaster WHERE id=%s", (assignment_id,))
record = mycursor.fetchone()
if record:
    filename = record[0]
    filepath = os.path.join("assignment_uploads", filename)
    # Delete file if exists
    if os.path.exists(filepath):
        os.remove(filepath)

# ----------------------------
# Delete record from DB
# ----------------------------
try:
    mycursor.execute("DELETE FROM assignmentmaster WHERE id=%s", (assignment_id,))
    mydb.commit()
    print(f"""
    <script>
        alert('Assignment Deleted Successfully!');
        window.location.href='AssignmentMasterList.py';
    </script>
    """)
except Exception as e:
    print(f"<h3 style='color:red;'>Error: {e}</h3>")
    mydb.rollback()

# ----------------------------
# Close connection
# ----------------------------
mycursor.close()
mydb.close()
