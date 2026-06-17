#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import mysql.connector
import os
import http.cookies
import cgi
import cgitb
cgitb.enable()

print("Content-Type:text/html\n")

# ------------------ DB Connection ------------------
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

# ------------------ Fetch Faculty ID ------------------
cookie = http.cookies.SimpleCookie()
cookie.load(os.environ.get("HTTP_COOKIE", ""))
faculty_id = cookie.get("faculty_id")

form = cgi.FieldStorage()
if form.getvalue("id"):
    faculty_id = form.getvalue("id")

if not faculty_id:
    print("<h3 style='color:red;'>Session expired! Please login again.</h3>")
    exit()

faculty_id = faculty_id.value if hasattr(faculty_id, 'value') else faculty_id

# ------------------ Fetch Faculty Record ------------------
cursor.execute("""
    SELECT f.*, d.DepartmentName 
    FROM addfaculties f 
    LEFT JOIN departmentmaster d ON f.Department = d.id 
    WHERE f.id=%s
""", (faculty_id,))
faculty = cursor.fetchone()

if not faculty:
    print("<h3 style='color:red;'>Faculty record not found!</h3>")
    exit()

# ------------------ Fetch Department List ------------------
cursor.execute("SELECT id, DepartmentName FROM departmentmaster")
departments = cursor.fetchall()

# ------------------ HTML Edit Form ------------------
print(f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Edit Profile</title>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
    <style>
        body {{
            background-color: #f2f3f7;
            font-family: 'Segoe UI', sans-serif;
        }}
        .container {{
            max-width: 800px;
            margin: 40px auto;
            background: white;
            border-radius: 10px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            padding: 25px 40px;
        }}
        .form-control {{
            border-radius: 20px;
        }}
        .btn-save {{
            background-color: #007bff;
            color: white;
            border-radius: 25px;
            padding: 8px 25px;
        }}
        .btn-save:hover {{
            background-color: #0056b3;
        }}
        img {{
            width: 120px;
            height: 120px;
            border-radius: 50%;
            margin-bottom: 10px;
        }}
    </style>
</head>
<body>
<div class="container">
    <h3 class="text-center mb-4">Edit Profile</h3>
    <form action="MyAccountUpdate.py" method="post" enctype="multipart/form-data">

        <div class="text-center mb-3">
            <img src="upload/faculty/{faculty['id']}/{faculty['Photo']}" alt="Profile Photo"><br>
            <input type="file" name="Photo" class="form-control-file mt-2">
        </div>

        <input type="hidden" name="id" value="{faculty['id']}">

        <div class="form-row">
            <div class="form-group col-md-4">
                <label>First Name</label>
                <input type="text" name="FirstName" value="{faculty['FirstName']}" class="form-control" required>
            </div>
            <div class="form-group col-md-4">
                <label>Middle Name</label>
                <input type="text" name="MiddleName" value="{faculty['MiddleName']}" class="form-control">
            </div>
            <div class="form-group col-md-4">
                <label>Last Name</label>
                <input type="text" name="LastName" value="{faculty['LastName']}" class="form-control" required>
            </div>
        </div>

        <div class="form-row">
            <div class="form-group col-md-6">
                <label>Gender</label>
                <input type="text" name="Gender" value="{faculty['Gender']}" class="form-control" required>
            </div>
            <div class="form-group col-md-6">
                <label>Date of Birth</label>
                <input type="date" name="DateOfBirth" value="{faculty['DateOfBirth']}" class="form-control" required>
            </div>
        </div>

        <div class="form-row">
            <div class="form-group col-md-4">
                <label>Age</label>
                <input type="number" name="Age" value="{faculty['Age']}" class="form-control" required>
            </div>
            <div class="form-group col-md-8">
                <label>Email</label>
                <input type="email" name="Email" value="{faculty['Email']}" class="form-control" required>
            </div>
        </div>

        <div class="form-row">
            <div class="form-group col-md-6">
                <label>Phone</label>
                <input type="text" name="PhoneNo" value="{faculty['PhoneNo']}" class="form-control" required>
            </div>
            <div class="form-group col-md-6">
                <label>Designation</label>
                <input type="text" name="Designation" value="{faculty['Designation']}" class="form-control" required>
            </div>
        </div>

        <div class="form-group">
            <label>Department</label>
            <select name="Department" class="form-control" required>
                <option value="">Select Department</option>
""")

# populate departments
for dept in departments:
    selected = "selected" if dept["id"] == faculty["Department"] else ""
    print(f"<option value='{dept['id']}' {selected}>{dept['DepartmentName']}</option>")

print(f"""
            </select>
        </div>

        <div class="form-row">
            <div class="form-group col-md-5">
                <label>Street</label>
                <input type="text" name="Street" value="{faculty['Street']}" class="form-control">
            </div>
            <div class="form-group col-md-5">
                <label>City</label>
                <input type="text" name="City" value="{faculty['City']}" class="form-control">
            </div>
            <div class="form-group col-md-2">
                <label>Pincode</label>
                <input type="text" name="Pincode" value="{faculty['Pincode']}" class="form-control">
            </div>
        </div>

        <div class="text-center">
            <button type="submit" class="btn-save">Save Changes</button>
        </div>

    </form>
</div>
</body>
</html>
""")

cursor.close()
mydb.close()
