#!C:/Python310/python.exe
# -*- coding: utf-8 -*-

import cgi, cgitb, mysql.connector
cgitb.enable()

print("Content-Type: text/html\n")

form = cgi.FieldStorage()
sid = form.getvalue("sid")

con = mysql.connector.connect(host="localhost", user="", password="", database="college")
cur = con.cursor(dictionary=True)

cur.execute("SELECT * FROM inquiries WHERE sid=%s ORDER BY created_at DESC", (sid,))
data = cur.fetchall()

print("<h2 style='text-align:center;color:#fff;'>📬 Your Inquiries</h2>")
print("<table border='1' cellspacing='0' cellpadding='10' style='width:90%;margin:auto;background:white;'>")
print("<tr><th>Subject</th><th>Message</th><th>Status</th><th>Date</th></tr>")

for i in data:
    print(f"<tr><td>{i['subject']}</td><td>{i['message']}</td><td>{i['status']}</td><td>{i['created_at']}</td></tr>")

print("</table>")
