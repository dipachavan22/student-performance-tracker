#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector, sys

cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html\n")

form = cgi.FieldStorage()
id = form.getvalue("id")

if not id:
    print("<script>alert('Invalid record selected!');window.location.href='StudentMarksList.py';</script>")
    sys.exit()

try:
    mydb = mysql.connector.connect(host="localhost", user="", password="", database="college")
    mycursor = mydb.cursor()
    mycursor.execute("DELETE FROM studentmarks WHERE id=%s", (id,))
    mydb.commit()
    print("<script>alert('Record Deleted Successfully!');window.location.href='StudentMarksList.py';</script>")
except Exception as e:
    print(f"<h3 style='color:red;text-align:center;'>Error: {e}</h3>")
finally:
    mycursor.close()
    mydb.close()
