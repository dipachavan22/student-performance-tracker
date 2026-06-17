#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector
cgitb.enable()


print("Content-Type:text/html\n")


form = cgi.FieldStorage()
iid = form.getvalue('id')


con = mysql.connector.connect(host='localhost', user='', password='', database='college')
cur = con.cursor()
cur.execute("DELETE FROM inquiries WHERE id=%s", (iid,))
con.commit()


print("<script>alert('Inquiry Deleted'); window.location.href='InquiryListFaculty.py';</script>")