#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector
cgitb.enable()


#print("Content-Type:text/html\n")


import FacultyHeader # ✅ unchanged


con = mysql.connector.connect(
host='localhost', user='', password='', database='college'
)
cur = con.cursor()


cur.execute("SELECT id, student_id, title, message, status, created_at FROM inquiries ORDER BY id ASC")
rows = cur.fetchall()


print("""
<div class='container mt-5'Style='margin-left: 300px; margin-top: 150px !important;'>
<h3>All Student Inquiries</h3>
<table class='table table-striped'>
<tr>
<th>ID</th><th>Student ID</th><th>Title</th><th>Message</th><th>Status</th><th>Update</th><th>Delete</th>
</tr>
""")


for r in rows:
    print(f"""
<tr>
<td>{r[0]}</td>
<td>{r[1]}</td>
<td>{r[2]}</td>
<td>{r[3]}</td>
<td>{r[4]}</td>
<td>
<form method='get' action='InquiryStatusUpdate.py'>
<input type='hidden' name='id' value='{r[0]}'>
<select name='status' onchange='this.form.submit()'>
<option {'selected' if r[4]=='Pending' else ''}>Pending</option>
<option {'selected' if r[4]=='Solved' else ''}>Solved</option>
</select>
</form>
</td>
<td><a href='InquiryDelete.py?id={r[0]}' onclick="return confirm('Delete?')">Delete</a></td>
</tr>
""")


print("</table></div>")