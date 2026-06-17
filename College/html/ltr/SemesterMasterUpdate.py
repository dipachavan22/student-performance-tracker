#!C:/Python310/python.exe
import cgi      # html support
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")
form=cgi.FieldStorage()
# print(form)
id=form.getvalue("id")
# print(id)
SemesterName=form.getvalue("SemesterName")
# print(SemesterName)
Description=form.getvalue("Description")
# print(Description)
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
query=f""" UPDATE semestermaster SET SemesterName='{SemesterName}',Description='{Description}' WHERE id={id}"""
# print(query)
mycursor.execute(query)
mydb.commit()
print(f"""
<script>
alert("Data Updated");   
location.href="SemesterMasterList.py";
</script>
""")    