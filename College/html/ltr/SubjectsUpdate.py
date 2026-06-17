#!C:/Python310/python.exe
import cgi      # html support
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")
form=cgi.FieldStorage()
# print(form)
id=form.getvalue("id")
# print(id)
SubjectName=form.getvalue("SubjectName")
# print(SubjectName)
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
query=f""" UPDATE addsubject SET SubjectName='{SubjectName}',Description='{Description}' WHERE id={id}"""
# print(query)
mycursor.execute(query)
mydb.commit()
print(f"""
<script>
alert("Data Updated");   
location.href="AddSubjectList.py";
</script>
""")    