#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector

cgitb.enable()
print("Content-Type:text/html; charset=utf-8\n")

form = cgi.FieldStorage()
id = form.getvalue("id")

if not id:
    print("<h3>Error: Missing designation ID</h3>")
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

# Delete record
mycursor.execute("DELETE FROM designationmaster WHERE id=%s", (id,))
mydb.commit()

mycursor.close()
mydb.close()

print("""
<script>
alert('Designation deleted successfully!');
window.location.href='DesignationList.py';
</script>
""")
