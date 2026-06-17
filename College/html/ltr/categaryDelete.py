#!C:/Python310/python.exe
import cgi      # html support
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")
form=cgi.FieldStorage()
cid=form.getvalue("cid")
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
query=f""" DELETE FROM categary WHERE id={cid}"""   
# print(query)
mycursor.execute(query)
mydb.commit()
print(f"""
<script>
alert("Data Deleted");   
location.href="categaryList.py";
</script>
""")
