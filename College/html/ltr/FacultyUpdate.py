#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import os
import sys

cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

# ---------------------------
# Get faculty ID
# ---------------------------
form = cgi.FieldStorage()
faculty_id = form.getvalue("id")

if not faculty_id:
    print("<h3>Error: Missing Faculty ID</h3>")
    sys.exit()

# ---------------------------
# Get form values
# ---------------------------
FirstName = form.getvalue("FirstName")
MiddleName = form.getvalue("MiddleName")
LastName = form.getvalue("LastName")
Gender = form.getvalue("Gender")
DateOfBirth = form.getvalue("DateOfBirth")
Age = form.getvalue("Age")
Email = form.getvalue("Email")
PhoneNo = form.getvalue("PhoneNo")
Password = form.getvalue("Password")
Designation = form.getvalue("Designation")
Department = form.getvalue("Department")
Street = form.getvalue("Street")
City = form.getvalue("City")
Pincode = form.getvalue("Pincode")

# ---------------------------
# Database connection
# ---------------------------
mydb = mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor(buffered=True)

# ---------------------------
# Get old photo from DB
# ---------------------------
mycursor.execute("SELECT Photo FROM addfaculties WHERE id=%s", (faculty_id,))
result = mycursor.fetchone()
old_photo = result[0] if result else None
photo_filename = old_photo  # default: keep old photo if no new photo uploaded

# ---------------------------
# Handle new photo upload
# ---------------------------
if "Photo" in form and form["Photo"].filename:
    photo_item = form["Photo"]
    _, ext = os.path.splitext(photo_item.filename)
    ext = ext.lower()

    if ext not in ['.jpg', '.jpeg', '.png', '.gif']:
        print(f"<h3>Error: Invalid file type '{ext}'!</h3>")
        sys.exit()

    # Upload directory
    upload_dir = f"C:/xampp/htdocs/College/html/ltr/upload/faculty/{faculty_id}"
    os.makedirs(upload_dir, exist_ok=True)

    # Delete all old photos for this faculty
    if os.path.exists(upload_dir):
        for f in os.listdir(upload_dir):
            if f.startswith(f"faculty_{faculty_id}"):
                old_file_path = os.path.join(upload_dir, f)
                if os.path.exists(old_file_path):
                    os.remove(old_file_path)

    # Save new photo
    photo_filename = f"faculty_{faculty_id}{ext}"
    new_file_path = os.path.join(upload_dir, photo_filename)
    with open(new_file_path, "wb") as f:
        f.write(photo_item.file.read())

# ---------------------------
# Update faculty record in database
# ---------------------------
update_query = """
UPDATE addfaculties
SET FirstName=%s, MiddleName=%s, LastName=%s, Gender=%s, DateOfBirth=%s, Age=%s,
Email=%s, PhoneNo=%s, Password=%s, Designation=%s, Department=%s,
Street=%s, City=%s, Pincode=%s, Photo=%s
WHERE id=%s
"""
mycursor.execute(update_query, (
    FirstName, MiddleName, LastName, Gender, DateOfBirth, Age,
    Email, PhoneNo, Password, Designation, Department,
    Street, City, Pincode, photo_filename, faculty_id
))
mydb.commit()

# ---------------------------
# Close database connection
# ---------------------------
mycursor.close()
mydb.close()

# ---------------------------
# Redirect to faculty list
# ---------------------------
print("""
<script>
alert("✅ Faculty updated successfully!");
window.location.href='FacultyList.py';
</script>
""")
