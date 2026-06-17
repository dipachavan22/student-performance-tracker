#!C:/Python310/python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()

print("Content-Type:text/html\n")

form = cgi.FieldStorage()
year_id = form.getvalue("id")
YearName = form.getvalue("YearName")
Description = form.getvalue("Description")

# DB connection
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

# Update record
query = "UPDATE yearmaster SET YearName=%s, Description=%s WHERE id=%s"
mycursor.execute(query, (YearName, Description, year_id))
mydb.commit()

# Redirect with alert
print("""
<script>
    alert("Year Updated Successfully!");
    location.href="YearList.py";
</script>
""")
