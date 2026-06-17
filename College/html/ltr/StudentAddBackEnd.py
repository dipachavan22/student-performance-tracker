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

# Enable debugging and UTF-8 output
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
SelectDepartmentName = form.getvalue("SelectDepartmentName")
SelectYear = form.getvalue("SelectYear")
SelectDivision = form.getvalue("SelectDivision")
RollNo = form.getvalue("RollNo")
Street = form.getvalue("Street")
City = form.getvalue("City")
PinCode = form.getvalue("PinCode")
ParentAadharNo = form.getvalue("ParentAadharNo")
Password = form.getvalue("Password")
Email = form.getvalue("Email")

Photo = form['Photo'] if 'Photo' in form else None
QRPhoto = form['QRPhoto'] if 'QRPhoto' in form else None

# ----------------------------
# Database Connection
# ----------------------------
try:
    mydb = mysql.connector.connect(
        host="localhost",
        user="",
        password="",
        database="college",
        ssl_disabled=True,
        use_pure=True
    )
    mycursor = mydb.cursor(buffered=True)
except mysql.connector.Error as err:
    print(f"<h3>Database connection error: {err}</h3>")
    sys.exit()

# ----------------------------
# Step 1: Insert student record (without photos)
# ----------------------------
insert_query = """
INSERT INTO studentadd
(
    FirstName, MiddleName, LastName, Gender, DateOfBirth,
    SelectDepartmentName, SelectYear, SelectDivision,
    RolINo, Street, City, `Pin Code`,
    Password, Email, ParentAadharNo
)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

try:
    mycursor.execute(insert_query, (
        FirstName, MiddleName, LastName, Gender, DateOfBirth,
        SelectDepartmentName, SelectYear, SelectDivision,
        RollNo, Street, City, PinCode,
        Password, Email, ParentAadharNo
    ))
    mydb.commit()
    student_id = mycursor.lastrowid
    success = True
except mysql.connector.Error as err:
    success = False
    print(f"<h3>❌ Database Insert Error: {err}</h3>")
    student_id = None

# ----------------------------
# Step 2: Save Photo and QRPhoto (after student_id is known)
# ----------------------------
if success and student_id:
    base_dir = r"C:\xampp\htdocs\College\html\ltr\upload\student"
    student_dir = os.path.join(base_dir, str(student_id))
    os.makedirs(student_dir, exist_ok=True)

    photo_filename = None
    qr_filename = None

    # --- Save Student Photo ---
    if Photo is not None and Photo.filename:
        photo_filename = os.path.basename(Photo.filename)
        photo_path = os.path.join(student_dir, photo_filename)
        with open(photo_path, "wb") as f:
            f.write(Photo.file.read())

    # --- Save QR Photo ---
    if QRPhoto is not None and QRPhoto.filename:
        qr_filename = os.path.basename(QRPhoto.filename)
        qr_path = os.path.join(student_dir, qr_filename)
        with open(qr_path, "wb") as f:
            f.write(QRPhoto.file.read())

    # --- Step 3: Update database with file names ---
    update_query = """
    UPDATE studentadd
    SET Photo = %s, QRPhoto = %s
    WHERE id = %s
    """
    try:
        mycursor.execute(update_query, (photo_filename, qr_filename, student_id))
        mydb.commit()
    except mysql.connector.Error as err:
        print(f"<h3>⚠️ Photo Update Error: {err}</h3>")

# ----------------------------
# Step 4: Send Email Confirmation
# ----------------------------
if success:
    sender_email = "shraddhadthorat2001@gmail.com"
    receiver_email = Email
    app_password = "dfzu cmsd cfya pefx"  # <-- your Gmail app password

    subject = "Registration Successful - Vidyapeeth Institute of Technology"
    body = f"""
Dear {FirstName} {LastName},

🎓 Congratulations! Your registration has been successfully completed.

You can now log in to the Vidyapeeth Institute of Technology portal using:

📧 Email: {Email}
🔑 Password: {Password}

Department: {SelectDepartmentName}
Year: {SelectYear}
Division: {SelectDivision}
Roll No: {RollNo}

Thank you for joining our institution!

Best regards,
Vidyapeeth Institute of Technology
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
        print(f"<h3>⚠️ Email not sent: {e}</h3>")

# ----------------------------
# Step 5: Cleanup & Redirect
# ----------------------------
mycursor.close()
mydb.close()

if success:
    print(f"""
    <script>
        alert("✅ Student added successfully!\\nPhotos saved inside folder ID {student_id}.\\nEmail sent to {Email}.");
        window.location.href = "StudentList.py";
    </script>
    """)
else:
    print("""
    <script>
        alert("❌ Failed to add student. Please try again.");
        window.location.href = "StudentAdd.py";
    </script>
    """)
