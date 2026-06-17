#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import sys

cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

form = cgi.FieldStorage()
id = form.getvalue("id")
DesignationName = form.getvalue("DesignationName")
DesignationDescription = form.getvalue("DesignationDescription")

if not id or not DesignationName or not DesignationDescription:
    print("<h3>Error: Missing data!</h3>")
    sys.exit()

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

# Update record
query = """
UPDATE designationmaster
SET DesignationName=%s, DesignationDescription=%s
WHERE id=%s
"""
mycursor.execute(query, (DesignationName, DesignationDescription, id))
mydb.commit()

mycursor.close()
mydb.close()

print("""
<script>
alert('✅ Designation updated successfully!');
window.location.href='DesignationList.py';
</script>
""")
