#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import sys
import os
import qrcode

# Enable error display
cgitb.enable()
sys.stderr = sys.stdout  # Show errors in browser
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

# -----------------------------
# Retrieve Form Data
# -----------------------------
form = cgi.FieldStorage()
student_id = form.getvalue("id")

if not student_id:
    print("<h3 style='color:red;'>Error: No student ID provided!</h3>")
    sys.exit()

# Text fields
FirstName = form.getvalue("FirstName")
MiddleName = form.getvalue("MiddleName")
LastName = form.getvalue("LastName")
Gender = form.getvalue("Gender")
DateOfBirth = form.getvalue("DateOfBirth")
SelectDepartmentName = form.getvalue("SelectDepartmentName")
SelectYear = form.getvalue("SelectYear")
SelectDivision = form.getvalue("SelectDivision")
RolINo = form.getvalue("RolINo")
Street = form.getvalue("Street")
City = form.getvalue("City")
PinCode = form.getvalue("PinCode")
Email = form.getvalue("Email")
ParentAadharNo = form.getvalue("ParentAadharNo")
Password = form.getvalue("Password")

# -----------------------------
# Handle Photo Upload
# -----------------------------
photo_field = form['Photo'] if 'Photo' in form else None
photo_filename = None

# ✅ Each student gets their own folder
base_upload_dir = r"C:\xampp\htdocs\College\html\ltr\upload\student"
student_folder = os.path.join(base_upload_dir, str(student_id))

# ✅ Create folder if not exists
os.makedirs(student_folder, exist_ok=True)

# ✅ Save photo (if uploaded)
if photo_field is not None and getattr(photo_field, 'filename', None):
    raw_filename = os.path.basename(photo_field.filename)
    file_ext = os.path.splitext(raw_filename)[1]
    photo_filename = f"photo{file_ext}"  # always saved as photo.jpg/png etc.
    file_path = os.path.join(student_folder, photo_filename)

    # Save uploaded image
    with open(file_path, 'wb') as f:
        f.write(photo_field.file.read())

# -----------------------------
# Generate and Save QR Code
# -----------------------------
qr_data = (
    f"ID: {student_id}\n"
    f"Name: {FirstName} {MiddleName} {LastName}\n"
    f"Roll No: {RolINo}\n"
    f"Department: {SelectDepartmentName}\n"
    f"Year: {SelectYear}\n"
    f"Division: {SelectDivision}\n"
    f"Email: {Email}\n"
    f"Aadhar No: {ParentAadharNo}"
)

qr_img = qrcode.make(qr_data)
qr_filename = "qr.png"
qr_path = os.path.join(student_folder, qr_filename)
qr_img.save(qr_path)

# -----------------------------
# Database connection
# -----------------------------
mydb = mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor()

# -----------------------------
# Build SQL Query
# -----------------------------
try:
    if photo_filename:
        update_query = """
            UPDATE studentadd SET 
                FirstName=%s,
                MiddleName=%s,
                LastName=%s,
                Gender=%s,
                DateOfBirth=%s,
                SelectDepartmentName=%s,
                SelectYear=%s,
                SelectDivision=%s,
                RolINo=%s,
                Street=%s,
                City=%s,
                `Pin Code`=%s,
                Email=%s,
                ParentAadharNo=%s,
                Password=%s,
                Photo=%s,
                QRPhoto=%s       -- ✅ changed from QRCode to QRPhoto
            WHERE id=%s
        """
        values = (
            FirstName, MiddleName, LastName, Gender, DateOfBirth,
            SelectDepartmentName, SelectYear, SelectDivision,
            RolINo, Street, City, PinCode, Email,
            ParentAadharNo, Password, photo_filename, qr_filename, student_id
        )
    else:
        update_query = """
            UPDATE studentadd SET 
                FirstName=%s,
                MiddleName=%s,
                LastName=%s,
                Gender=%s,
                DateOfBirth=%s,
                SelectDepartmentName=%s,
                SelectYear=%s,
                SelectDivision=%s,
                RolINo=%s,
                Street=%s,
                City=%s,
                `Pin Code`=%s,
                Email=%s,
                ParentAadharNo=%s,
                Password=%s,
                QRPhoto=%s       -- ✅ changed from QRCode to QRPhoto
            WHERE id=%s
        """
        values = (
            FirstName, MiddleName, LastName, Gender, DateOfBirth,
            SelectDepartmentName, SelectYear, SelectDivision,
            RolINo, Street, City, PinCode, Email,
            ParentAadharNo, Password, qr_filename, student_id
        )

    mycursor.execute(update_query, values)
    mydb.commit()

    print("""
        <script>
            alert('✅ Student updated successfully with QR Photo!');
            window.location.href='StudentList.py';
        </script>
    """)

except Exception as e:
    print(f"<h3 style='color:red;'>Database Error: {e}</h3>")

# -----------------------------
# Cleanup
# -----------------------------
mycursor.close()
mydb.close()
