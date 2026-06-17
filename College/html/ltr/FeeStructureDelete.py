#!C:/Python310/python.exe
import cgi
import cgitb
import mysql.connector

cgitb.enable()
print("Content-Type:text/html; charset=utf-8\n")

form = cgi.FieldStorage()
fee_id = form.getvalue("id")
if not fee_id:
    print("<h3>Error: Fee ID missing!</h3>")
    exit()

# DB
mydb = mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor(buffered=True)

mycursor.execute("DELETE FROM fessstructure WHERE id=%s", (fee_id,))
mydb.commit()
mycursor.close()
mydb.close()

print("""
<script>
alert('Fee Structure deleted successfully!');
window.location.href='FeeStructureList.py';
</script>
""")
