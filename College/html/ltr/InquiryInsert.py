#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector
cgitb.enable()


print("Content-Type:text/html\n")


form = cgi.FieldStorage()
student_id = form.getvalue('student_id')
title = form.getvalue('title')
message = form.getvalue('message')


con = mysql.connector.connect(
host='localhost', user='', password='', database='college'
)
cur = con.cursor()


cur.execute(
"INSERT INTO inquiries (student_id, title, message) VALUES (%s,%s,%s)",
(student_id, title, message)
)
con.commit()


print(f"""
<script>
alert('Inquiry Submitted Successfully');
window.location.href='InquiryListStudent.py?student_id={student_id}';
</script>
""")