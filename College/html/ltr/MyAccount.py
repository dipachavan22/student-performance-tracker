#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import mysql.connector
import os
import http.cookies
import cgitb
cgitb.enable()

print("Content-Type:text/html\n")

# ------------------ Database Connection ------------------
try:
    mydb = mysql.connector.connect(
        host="localhost",
        user="",
        password="",
        database="college",
        ssl_disabled=True,
        use_pure=True
    )
    cursor = mydb.cursor(dictionary=True)

except Exception as e:
    print(f"<h3 style='color:red;'>Database Connection Error: {e}</h3>")
    exit()

# ------------------ Fetch faculty_id from Cookie ------------------
cookie = http.cookies.SimpleCookie()
cookie.load(os.environ.get("HTTP_COOKIE", ""))
faculty_id = cookie.get("faculty_id")

if not faculty_id:
    print("<h3 style='color:red;'>Session expired! Please login again.</h3>")
    exit()

faculty_id = faculty_id.value

# ------------------ Fetch Faculty Details ------------------
cursor.execute("SELECT * FROM addfaculties WHERE id=%s", (faculty_id,))
faculty = cursor.fetchone()

if not faculty:
    print("<h3 style='color:red;'>Faculty record not found!</h3>")
    exit()

# ------------------ HTML Profile Display ------------------
print(f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>My Profile</title>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
    <style>
        body {{
            background-color: #f2f3f7;
            font-family: 'Segoe UI', sans-serif;
        }}
        .profile-card {{
            max-width: 700px;
            margin: 50px auto;
            background: #fff;
            border-radius: 15px;
            box-shadow: 0px 2px 10px rgba(0,0,0,0.1);
            overflow: hidden;
        }}
        .profile-header {{
            background: #007bff;
            color: white;
            text-align: center;
            padding: 30px;
        }}
        .profile-header img {{
            width: 120px;
            height: 120px;
            border-radius: 50%;
            border: 4px solid #fff;
        }}
        .profile-body {{
            padding: 20px 30px;
        }}
        .info-row {{
            display: flex;
            justify-content: space-between;
            padding: 8px 0;
            border-bottom: 1px solid #eee;
        }}
        .info-label {{
            font-weight: bold;
            color: #333;
        }}
        .btn-edit {{
            background: #007bff;
            color: white;
            border-radius: 25px;
            padding: 8px 20px;
            text-decoration: none;
        }}
        .btn-edit:hover {{
            background: #0056b3;
        }}
    </style>
</head>
<body>

<div class="profile-card">
    <div class="profile-header">
    <img src="/college/html/ltr/upload/faculty/{faculty['id']}/{faculty['Photo']}" alt="Profile Photo">

    <h3>{faculty['FirstName']} {faculty['MiddleName']} {faculty['LastName']}</h3>
    <p>{faculty['Designation']}</p>
   </div>

    <div class="profile-body">
        <div class="info-row"><span class="info-label">Gender:</span> <span>{faculty['Gender']}</span></div>
        <div class="info-row"><span class="info-label">Date of Birth:</span> <span>{faculty['DateOfBirth']}</span></div>
        <div class="info-row"><span class="info-label">Age:</span> <span>{faculty['Age']}</span></div>
        <div class="info-row"><span class="info-label">Email:</span> <span>{faculty['Email']}</span></div>
        <div class="info-row"><span class="info-label">Phone:</span> <span>{faculty['PhoneNo']}</span></div>
        <div class="info-row"><span class="info-label">Address:</span> <span>{faculty['Street']}, {faculty['City']} - {faculty['Pincode']}</span></div>
    </div>

    <div class="text-center mb-3">
        <a href="MyAccountEdit.py?id={faculty['id']}" class="btn-edit">Edit Profile</a>
    </div>
</div>

</body>
</html>
""")

cursor.close()
mydb.close()
