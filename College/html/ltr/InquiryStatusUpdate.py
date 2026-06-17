#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector
cgitb.enable()


print("Content-Type:text/html\n")


form = cgi.FieldStorage()
iid = form.getvalue('id')
status = form.getvalue('status')


con = mysql.connector.connect(host='localhost', user='', password='', database='college')
cur = con.cursor()
cur.execute("UPDATE inquiries SET status=%s WHERE id=%s", (status, iid))
con.commit()


print("<script>alert('Status Updated'); window.location.href='InquiryListFaculty.py';</script>")