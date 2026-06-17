#!C:/Python310/python.exe
import cgi      # html support
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")
form=cgi.FieldStorage()
# print(form)
DivisionName=form.getvalue("DivisionName")
# print(DivisionName)
Description=form.getvalue("Description")
print(Description)
import mysql.connector
mydb=mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled="True",
    use_pure="True"
)
mycursor=mydb.cursor()
query=f"""insert into divisionmaster(DivisionName,Description) values('{DivisionName}','{Description}')"""
print(query)
mycursor.execute(query)
mydb.commit()
print(f"""
<script>
alert("Data Inserted")
location.href="DivisionMasterList.py"
</script>
""")