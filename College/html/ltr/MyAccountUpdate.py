#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import os
import shutil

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

# ------------------ Get Form Data ------------------
form = cgi.FieldStorage()
faculty_id = form.getvalue("id")

if not faculty_id:
    print("<h3 style='color:red;'>Invalid faculty ID!</h3>")
    exit()

# Get text fields
FirstName = form.getvalue("FirstName")
MiddleName = form.getvalue("MiddleName")
LastName = form.getvalue("LastName")
Gender = form.getvalue("Gender")
DateOfBirth = form.getvalue("DateOfBirth")
Age = form.getvalue("Age")
Email = form.getvalue("Email")
PhoneNo = form.getvalue("PhoneNo")
Designation = form.getvalue("Designation")
Department = form.getvalue("Department")
Street = form.getvalue("Street")
City = form.getvalue("City")
Pincode = form.getvalue("Pincode")

# ------------------ Handle Photo Upload ------------------
photo_field = form['Photo'] if 'Photo' in form else None
photo_name = None

# Create directory if not exist
upload_dir = f"C:/xampp/htdocs/college/html/ltr/upload/faculty/{faculty_id}/"
os.makedirs(upload_dir, exist_ok=True)

if photo_field is not None and photo_field.filename:
    # Extract file name
    file_name = os.path.basename(photo_field.filename)
    photo_name = f"faculty_{faculty_id}" + os.path.splitext(file_name)[1]  # e.g., faculty_2.png
    photo_path = os.path.join(upload_dir, photo_name)

    # Save new image
    with open(photo_path, 'wb') as f:
        shutil.copyfileobj(photo_field.file, f)

    # Update photo field in DB
    cursor.execute("UPDATE addfaculties SET Photo=%s WHERE id=%s", (photo_name, faculty_id))
    mydb.commit()

# ------------------ Update Other Fields ------------------
update_query = """
UPDATE addfaculties 
SET FirstName=%s, MiddleName=%s, LastName=%s, Gender=%s, DateOfBirth=%s, Age=%s,
    Email=%s, PhoneNo=%s, Designation=%s, Department=%s, Street=%s, City=%s, Pincode=%s
WHERE id=%s
"""

cursor.execute(update_query, (
    FirstName, MiddleName, LastName, Gender, DateOfBirth, Age,
    Email, PhoneNo, Designation, Department, Street, City, Pincode, faculty_id
))
mydb.commit()

# ------------------ Confirmation Message ------------------
print(f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Profile Updated</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
<style>
body {{
    background-color: #f2f3f7;
    text-align: center;
    padding-top: 100px;
    font-family: 'Segoe UI', sans-serif;
}}
.card {{
    display: inline-block;
    padding: 30px 50px;
    background: white;
    border-radius: 15px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.2);
}}
a {{
    color: white;
}}
.btn-back {{
    background-color: #007bff;
    border-radius: 20px;
    padding: 10px 25px;
}}
</style>
</head>
<body>
    <div class="card">
        <h3> Profile Updated Successfully!</h3>
        <p>Your profile changes have been saved.</p>
        <a href="MyAccount.py" class="btn btn-back">Back to My Profile</a>
    </div>
</body>
</html>
""")

cursor.close()
mydb.close()
