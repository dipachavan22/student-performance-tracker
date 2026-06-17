#!C:/Python310/python.exe
import cgi      # html support
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")
form=cgi.FieldStorage()
id=form.getvalue("id")
Name=form.getvalue("Name")
Type=form.getvalue("Type")
Description=form.getvalue("Description")
import mysql.connector
mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="college",
    ssl_disabled="True",
    use_pure="True"
)   
mycursor=mydb.cursor()
query=f""" UPDATE categary SET Name='{Name}',Type='{Type}',Description='{Description}' WHERE id={id}"""
# print(query)
mycursor.execute(query)
mydb.commit()
print(f"""
<script>
alert("Data Updated");   
location.href="categaryList.py";
</script>
""")    