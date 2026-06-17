#!C:/Python310/python.exe
import cgi
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")

import mysql.connector
import header

# Database Connection
mydb = mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled="True",
    use_pure="True"
)
mycursor = mydb.cursor()

# Get ID from URL
form = cgi.FieldStorage()
record_id = form.getvalue("id")

if not record_id:
    print("<script>alert('No ID provided!');window.location.href='FacultiesAllotmentList.py';</script>")
else:
    try:
        # Delete record
        sql = "DELETE FROM facultiesallotment WHERE id=%s"
        mycursor.execute(sql, (record_id,))
        mydb.commit()
        print("<script>alert('Record deleted successfully!');window.location.href='FacultiesAllotmentList.py';</script>")
    except Exception as e:
        print(f"<script>alert('Error: {str(e)}');window.location.href='FacultiesAllotmentList.py';</script>")

import footer
