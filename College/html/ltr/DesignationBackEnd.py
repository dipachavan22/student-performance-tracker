#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import sys

# Enable CGI error display and UTF-8 output
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

# ----------------------------
# Get form values
# ----------------------------
form = cgi.FieldStorage()
DesignationName = form.getvalue("DesignationName")
DesignationDescription = form.getvalue("DesignationDescription")

if not DesignationName or not DesignationDescription:
    print("<h3>Error: All fields are required!</h3>")
    sys.exit()

# ----------------------------
# Database connection
# ----------------------------
mydb = mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor(buffered=True)

# ----------------------------
# Insert into designationmaster
# ----------------------------
insert_query = """
INSERT INTO designationmaster (DesignationName, DesignationDescription)
VALUES (%s, %s)
"""
mycursor.execute(insert_query, (DesignationName, DesignationDescription))
mydb.commit()

mycursor.close()
mydb.close()

# ----------------------------
# Success alert and redirect
# ----------------------------
print("""
<script>
alert('✅ Designation added successfully!');
window.location.href = 'DesignationList.py';
</script>
""")
