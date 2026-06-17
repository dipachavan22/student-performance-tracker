#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import sys

cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

form = cgi.FieldStorage()
Department = form.getvalue("Department")
Year = form.getvalue("Year")
HostelFees = float(form.getvalue("HostelFees") or 0)
TravelFees = float(form.getvalue("TravelFees") or 0)
CourseFees = float(form.getvalue("CourseFees") or 0)
DevelopmentFees = float(form.getvalue("DevelopmentFees") or 0)
TotalFees = HostelFees + TravelFees + CourseFees + DevelopmentFees

# DB connection
mydb = mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor(buffered=True)

# Insert record
query = """
INSERT INTO fessstructure (Department, Year, HostelFees, TravelFees, CourseFees, DevelopmentFees, TotalFees)
VALUES (%s, %s, %s, %s, %s, %s, %s)
"""
mycursor.execute(query, (Department, Year, HostelFees, TravelFees, CourseFees, DevelopmentFees, TotalFees))
mydb.commit()
mycursor.close()
mydb.close()

print("""
<script>
alert('✅ Fee Structure added successfully!');
window.location.href='FeeStructureList.py';
</script>
""")
