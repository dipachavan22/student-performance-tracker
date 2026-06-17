#!C:/Python310/python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()

print("Content-Type:text/html\n")

form = cgi.FieldStorage()
year_id = form.getvalue("id")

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

# Delete record
mycursor.execute("DELETE FROM yearmaster WHERE id=%s", (year_id,))
mydb.commit()

# Redirect with alert
print("""
<script>
    alert("Year Deleted Successfully!");
    location.href="YearList.py";
</script>
""")
