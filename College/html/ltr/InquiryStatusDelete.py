#!C:/Python310/python.exe
# -*- coding: utf-8 -*-

import cgi, cgitb, mysql.connector
cgitb.enable()

print("Content-Type: text/html\n")

form = cgi.FieldStorage()
iid = form.getvalue("id")
sid = form.getvalue("sid")

con = mysql.connector.connect(
    host="localhost", user="", password="", database="college"
)
cur = con.cursor()

query = "DELETE FROM inquiries WHERE id=%s"
cur.execute(query, (iid,))
con.commit()

print(f"""
<script>
alert('Inquiry Deleted Successfully!');
window.location.href='InquiryList.py?sid={sid}';
</script>
""")
