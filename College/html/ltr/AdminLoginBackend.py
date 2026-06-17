#!C:/Python310/python.exe
# -*- coding: utf-8 -*-

import cgi
import cgitb
import mysql.connector
import http.cookies
import datetime
import sys

# Enable debugging
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')

# Get form data
form = cgi.FieldStorage()
UserName = form.getvalue("UserName")
Phone = form.getvalue("Phone")
Password = form.getvalue("Password")
Role = form.getvalue("Role")  # e.g. 'HOD', 'Institute'

try:
    # Database connection
    mydb = mysql.connector.connect(
        host="localhost",
        user="",
        password="",
        database="college",
        ssl_disabled=True,
        use_pure=True
    )
    mycursor = mydb.cursor(dictionary=True)

    # ✅ Join addfaculties with designationmaster
    query = """
        SELECT f.*, d.DesignationName 
        FROM addfaculties f
        JOIN designationmaster d ON f.Designation = d.id
        WHERE f.FirstName = %s AND f.PhoneNo = %s 
              AND f.Password = %s AND d.DesignationName = %s
    """
    mycursor.execute(query, (UserName, Phone, Password, Role))
    record = mycursor.fetchone()

    if record:
        # ✅ Create session cookie
        cookie = http.cookies.SimpleCookie()
        cookie["faculty_id"] = str(record["id"])
        cookie["faculty_id"]["path"] = "/"
        cookie["faculty_id"]["expires"] = (
            datetime.datetime.utcnow() + datetime.timedelta(hours=1)
        ).strftime("%a, %d-%b-%Y %H:%M:%S GMT")

        # Print cookie first
        print(cookie.output())
        print("Content-Type:text/html\n")

        # ✅ Redirect based on DesignationName
        designation = record["DesignationName"]

        if designation == "Institute":
            print("<script>window.location.href='InstitutePanel.py';</script>")
        elif designation == "HOD":
            print("<script>window.location.href='HODPanel.py';</script>")
        elif designation in ["Faculties", "Class Teacher"]:
            print("<script>window.location.href='FacultyPanel.py';</script>")
        else:
            print("<h3 style='color:red;'>Invalid role assigned!</h3>")

    else:
        # Invalid credentials
        print("Content-Type:text/html\n")
        print("""
        <script>
        alert('Invalid username, phone, password, or role!');
        window.location.href='AdminLogin.py';
        </script>
        """)

except mysql.connector.Error as e:
    print("Content-Type:text/html\n")
    print(f"<h3 style='color:red;'>Database Error: {e}</h3>")

except Exception as e:
    print("Content-Type:text/html\n")
    print(f"<h3 style='color:red;'>Error: {e}</h3>")

finally:
    if 'mydb' in locals() and mydb.is_connected():
        mycursor.close()
        mydb.close()
