#!C:/Python310/python.exe
# -*- coding: utf-8 -*-

import cgi, cgitb, mysql.connector
cgitb.enable()

print("Content-Type: text/html\n")

form = cgi.FieldStorage()
iid = form.getvalue("id")       # inquiry id
status = form.getvalue("status")  # new status
sid = form.getvalue("sid")     # student id for redirect

con = mysql.connector.connect(
    host="localhost", user="", password="", database="college"
)
cur = con.cursor()

query = "UPDATE inquiries SET status=%s WHERE id=%s"
cur.execute(query, (status, iid))
con.commit()

print(f"""
<script>
alert('Status Updated Successfully!');
window.location.href='InquiryList.py?sid={sid}';
</script>
""")
