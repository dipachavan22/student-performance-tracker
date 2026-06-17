#!C:/Python310/python.exe
import cgi      # html support
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")
form=cgi.FieldStorage()
# print(form)
id=form.getvalue("id")
print(id)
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
query=f""" DELETE FROM divisionmaster WHERE id={id}"""   
# print(query)
mycursor.execute(query)
mydb.commit()
print(f"""
<script>
alert("Data Deleted");   
location.href="DivisionMasterList.py";
</script>
""")
