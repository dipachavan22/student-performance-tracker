#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import os
import sys

# Enable CGI debugging and UTF-8 output
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

# ----------------------------
# Get form data
# ----------------------------
form = cgi.FieldStorage()

id = form.getvalue("id")
CollegeName = form.getvalue("CollegeName")
EmailId = form.getvalue("EmailId")
InstituteCode = form.getvalue("InstituteCode")
PhoneNo = form.getvalue("PhoneNo")
EstablishYear = form.getvalue("EstablishYear")
Address = form.getvalue("Address")

if not id:
    print("<h3>Error: College ID is missing!</h3>")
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
# Fetch old logo from DB
# ----------------------------
mycursor.execute("SELECT CollegeLogoImage FROM collegemaster WHERE id=%s", (id,))
row = mycursor.fetchone()
old_logo = row[0] if row else None

# ----------------------------
# Handle file upload
# ----------------------------
uploadFileName = old_logo  # Default to old logo if no new file uploaded

if "CollegeLogoImage" in form and form["CollegeLogoImage"].filename:
    fileitem = form["CollegeLogoImage"]
    _, ext = os.path.splitext(fileitem.filename)
    ext = ext.lower()

    # Allow only image extensions
    if ext not in ['.jpg', '.jpeg', '.png', '.gif']:
        print(f"<h3>Error: Invalid file type '{ext}'. Only JPG, JPEG, PNG, GIF allowed!</h3>")
        sys.exit()

    uploadFileName = f"college_{id}{ext}"

    upload_dir = f"C:/xampp/htdocs/College/html/ltr/upload/college/{id}"
    os.makedirs(upload_dir, exist_ok=True)

    # ----------------------------
    # Delete all old logos for this college
    # ----------------------------
    if os.path.exists(upload_dir):
        for f in os.listdir(upload_dir):
            if f.startswith(f"college_{id}"):
                old_file_path = os.path.join(upload_dir, f)
                if os.path.exists(old_file_path):
                    os.remove(old_file_path)

    # Save new file
    file_path = os.path.join(upload_dir, uploadFileName)
    with open(file_path, "wb") as f:
        f.write(fileitem.file.read())

# ----------------------------
# Update record in database
# ----------------------------
update_query = """
UPDATE collegemaster
SET CollegeLogoImage=%s, CollegeName=%s, EmailId=%s, 
    InstituteCode=%s, PhoneNo=%s, EstablishYear=%s, Address=%s
WHERE id=%s
"""
mycursor.execute(update_query, (
    uploadFileName,
    CollegeName,
    EmailId,
    InstituteCode,
    PhoneNo,
    EstablishYear,
    Address,
    id
))
mydb.commit()

# ----------------------------
# Close connection
# ----------------------------
mycursor.close()
mydb.close()

# ----------------------------
# Success message
# ----------------------------
print("""
<script>
alert("✅ College updated successfully!");
window.location.href = "CollegeList.py";
</script>
""")
