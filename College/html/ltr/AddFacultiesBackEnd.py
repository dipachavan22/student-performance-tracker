#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import os
import sys
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Enable debugging
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

# ----------------------------
# Get form values
# ----------------------------
form = cgi.FieldStorage()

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

# Uploaded photo check
if "Photo" not in form or not form["Photo"].filename:
    print("<h3>Error: No photo uploaded!</h3>")
    sys.exit()

photo_item = form["Photo"]
_, ext = os.path.splitext(photo_item.filename)
ext = ext.lower()

if ext not in ['.jpg', '.jpeg', '.png', '.gif']:
    print(f"<h3>Error: Invalid file type '{ext}'. Only images allowed!</h3>")
    sys.exit()

# ----------------------------
# Database connection
# ----------------------------
mydb = mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor(buffered=True)

# ----------------------------
# Insert faculty record
# ----------------------------
insert_query = """
INSERT INTO addfaculties
(FirstName, MiddleName, LastName, Gender, DateOfBirth, Age, Email, PhoneNo, Password, Designation, Department, Street, City, Pincode, Photo)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""
temp_photo_name = "temp" + ext
mycursor.execute(insert_query, (
    FirstName, MiddleName, LastName, Gender, DateOfBirth, Age, Email, PhoneNo, Password,
    Designation, Department, Street, City, Pincode, temp_photo_name
))
mydb.commit()

# Get inserted faculty ID
faculty_id = mycursor.lastrowid

# ----------------------------
# Save uploaded photo
# ----------------------------
upload_dir = f"C:/xampp/htdocs/College/html/ltr/upload/faculty/{faculty_id}"
os.makedirs(upload_dir, exist_ok=True)

photo_name = f"faculty_{faculty_id}{ext}"
file_path = os.path.join(upload_dir, photo_name)
with open(file_path, "wb") as f:
    f.write(photo_item.file.read())

# Update database with correct photo name
update_query = "UPDATE addfaculties SET Photo=%s WHERE id=%s"
mycursor.execute(update_query, (photo_name, faculty_id))
mydb.commit()

# ----------------------------
# Send Email to Registered Faculty
# ----------------------------
sender_email = "shraddhadthorat2001@gmail.com"   # your Gmail
receiver_email = Email                            # faculty's email
app_password = "dfzu cmsd cfya pefx"              # your Gmail App Password

subject = "Registration Successful - Welcome to Vidyapeeth Institute of Technology"
body = f"""
Dear {FirstName} {LastName},

Your registration as a faculty member has been successfully completed.

You can now log in to the Vidyapeeth Institute of Technology using your registered email:
📧 Email: {Email}
🔑 Password: {Password}

Thank you for joining our institution!

Best regards,
Team Vidyapeeth Institute of Technology
"""

message = MIMEMultipart()
message["From"] = sender_email
message["To"] = receiver_email
message["Subject"] = subject
message.attach(MIMEText(body, "plain"))

try:
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender_email, app_password)
        server.send_message(message)
except Exception as e:
    print(f"<h3>Error sending email: {e}</h3>")

# ----------------------------
# Close DB connection
# ----------------------------
mycursor.close()
mydb.close()

# ----------------------------
# Success message and redirect
# ----------------------------
print(f"""
<script>
alert("✅ Faculty added successfully! Email sent to {Email}");
window.location.href = "FacultyList.py";
</script>
""")
