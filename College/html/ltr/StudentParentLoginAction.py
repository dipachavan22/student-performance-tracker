#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import http.cookies as Cookie
import sys

# Enable error tracking
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')

form = cgi.FieldStorage()
login_type = form.getvalue("login_type")

try:
    # ----------------------------- DATABASE CONNECTION -----------------------------
    mydb = mysql.connector.connect(
        host="localhost",
        user="",
        password="",
        database="college",
        ssl_disabled=True,
        use_pure=True
    )
    mycursor = mydb.cursor(dictionary=True)

    # ----------------------------- STUDENT LOGIN -----------------------------
    if login_type == "student":
        fname = form.getvalue("FirstName")
        password = form.getvalue("Password")

        mycursor.execute(
            "SELECT * FROM studentadd WHERE FirstName=%s AND Password=%s",
            (fname, password)
        )
        student = mycursor.fetchone()

        if student:
            cookie = Cookie.SimpleCookie()
            cookie["student_id"] = str(student["id"])
            cookie["student_id"]["path"] = "/"
            cookie["login_type"] = "student"
            cookie["login_type"]["path"] = "/"

            print(cookie.output())
            print("Content-Type:text/html; charset=utf-8\n")

            student_id = student["id"]
            student_name = student["FirstName"]
            student_photo = student.get("Photo", "student_photo.jpg")

            print(f"""
                <script>
                    localStorage.clear();
                    localStorage.setItem("id", '{student_id}');
                    localStorage.setItem("FirstName", '{student_name}');
                    localStorage.setItem("Photo", '{student_photo}');
                    alert('Student login successful!');
                    window.location.href='StudentPanel.py';
                </script>
            """)


        else:
            print("Content-Type:text/html; charset=utf-8\n")
            print("<script>alert('❌ Invalid student credentials!'); window.history.back();</script>")

    # ----------------------------- PARENT LOGIN -----------------------------
    elif login_type == "parent":
        aadhar_last4 = form.getvalue("ParentAadharNo")

        mycursor.execute(
            "SELECT * FROM studentadd WHERE RIGHT(ParentAadharNo, 4)=%s",
            (aadhar_last4,)
        )
        student = mycursor.fetchone()

        if student:
            cookie = Cookie.SimpleCookie()
            cookie["student_id"] = str(student["id"])
            cookie["student_id"]["path"] = "/"
            cookie["login_type"] = "parent"
            cookie["login_type"]["path"] = "/"

            print(cookie.output())
            print("Content-Type:text/html; charset=utf-8\n")

            student_id = student["id"]
            student_name = student["FirstName"]
            student_photo = student.get("Photo", "student_photo.jpg")

            print(f"""
                <script>
                    localStorage.clear();
                    localStorage.setItem("id", '{student_id}');
                    localStorage.setItem("FirstName", '{student_name}');
                    localStorage.setItem("Photo", '{student_photo}');
                    alert('Parent login successful!');
                    window.location.href='StudentPanel.py';
                </script>
            """)


        else:
            print("Content-Type:text/html; charset=utf-8\n")
            print("<script>alert('❌ Invalid Aadhar digits!'); window.history.back();</script>")

    # ----------------------------- INVALID LOGIN TYPE -----------------------------
    else:
        print("Content-Type:text/html; charset=utf-8\n")
        print("<script>alert('❌ Please select a valid login type!'); window.history.back();</script>")

except Exception as e:
    print("Content-Type:text/html; charset=utf-8\n")
    print(f"<h3 style='color:red;'>Error: {e}</h3>")

finally:
    try:
        mycursor.close()
        mydb.close()
    except:
        pass
