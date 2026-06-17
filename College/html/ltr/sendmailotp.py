#!C:\Python310\python.exe
import cgi, cgitb, mysql.connector, smtplib, random
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

cgitb.enable()
print("Content-Type: text/html\n")


# Step 1: Connect to the database
try:
    db = mysql.connector.connect(
        host="localhost",
        user="",
        password="",
        database="college",
        ssl_disabled=True
    )
    cursor = db.cursor()
except Exception as e:
    print(f"<h3>Database connection failed: {e}</h3>")
    exit()

# Step 2: Fetch email using faculty ID (example: id=1)
faculty_id = 1  # You can make this dynamic using form.getvalue("id")
query = "SELECT Email, FirstName FROM addfaculties WHERE id = %s"
cursor.execute(query, (faculty_id,))
result = cursor.fetchone()

if not result:
    print("<h3>No faculty found with the given ID!</h3>")
    db.close()
    exit()

receiver_email = result[0]
faculty_name = result[1]

# Step 3: Email configuration
sender_email = "shraddhadthorat2001@gmail.com"
password = "dfzu cmsd cfya pefx"  # App password (securely generated)

# Step 4: Email content
subject = "Registration Successful - Welcome to Our Portal!"
body = f"""Dear {faculty_name},

Your registration has been completed successfully.

Welcome aboard! You can now log in using your registered email and password.

Thank you for joining us!

Best regards,
Team College Management System
"""

# Step 5: Build and send the email
message = MIMEMultipart()
message["From"] = sender_email
message["To"] = receiver_email
message["Subject"] = subject
message.attach(MIMEText(body, "plain"))

try:
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender_email, password)
        server.send_message(message)
        print(f"<h3>Email sent successfully to {receiver_email}!</h3>")
except Exception as e:
    print(f"<h3>Error sending email: {e}</h3>")

db.close()
