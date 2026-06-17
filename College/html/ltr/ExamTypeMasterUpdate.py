#!C:/Python310/python.exe
import cgi      # html support
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")
form=cgi.FieldStorage()
# print(form)
id=form.getvalue("id")
# print(id)
ExamType=form.getvalue("ExamType")
# print(ExamType)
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
query=f""" UPDATE examtypemaster SET ExamType='{ExamType}',Description='{Description}' WHERE id={id}"""
# print(query)
mycursor.execute(query)
mydb.commit()
print(f"""
<script>
alert("Data Updated");   
location.href="ExamTypeMasterList.py";
</script>
""")    