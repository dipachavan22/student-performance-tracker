#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector, os, http.cookies
cgitb.enable()
print("Content-Type:text/html\n")

form = cgi.FieldStorage()
old_pass = form.getvalue("OldPassword")
new_pass = form.getvalue("NewPassword")
confirm_pass = form.getvalue("ConfirmPassword")

cookie = http.cookies.SimpleCookie()
cookie.load(os.environ.get("HTTP_COOKIE", ""))
faculty_id = cookie.get("faculty_id")

# Check if user is logged in
if not faculty_id:
    print("<script>alert('Session expired. Please login again.'); window.location.href='AdminLogin.py';</script>")
    exit()

if new_pass != confirm_pass:
    print("<script>alert('New Password and Confirm Password do not match!'); window.history.back();</script>")
    exit()

try:
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="college",
        ssl_disabled=True,
        use_pure=True
    )
    mycursor = mydb.cursor()

    # Check old password
    mycursor.execute("SELECT Password FROM addfaculties WHERE id=%s", (faculty_id.value,))
    row = mycursor.fetchone()

    if row and row[0] == old_pass:
        mycursor.execute("UPDATE addfaculties SET Password=%s WHERE id=%s", (new_pass, faculty_id.value))
        mydb.commit()
        print("<script>alert('Password changed successfully!'); window.location.href='HODPanel.py';</script>")
    else:
        print("<script>alert('Old password is incorrect!'); window.history.back();</script>")

    mycursor.close()
    mydb.close()

except Exception as e:
    print(f"<h3 style='color:red;'>Error: {str(e)}</h3>")
