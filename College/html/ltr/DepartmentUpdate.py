#!C:/Python310/python.exe
import cgi
import cgitb
import os
import mysql.connector

cgitb.enable()
print("Content-Type:text/html\n")

form = cgi.FieldStorage()

# ----------------------------
# Get form values
# ----------------------------
dept_id = form.getvalue("id")
oldlogo = form.getvalue("oldlogo")  # stored logo filename
DepartmentName = form.getvalue("DepartmentName")
DepartmentShortName = form.getvalue("DepartmentShortName")
DepartmentCode = form.getvalue("DepartmentCode")

# ----------------------------
# Database connection
# ----------------------------
mydb = mysql.connector.connect(
    host="localhost",
    port="3306",
    user="",
    password="",
    database="college",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor(dictionary=True)

# ----------------------------
# Handle logo upload
# ----------------------------
logo_item = form['DepartmentLogoImage'] if 'DepartmentLogoImage' in form else None
logo_name = oldlogo  # default = old logo

if logo_item is not None and getattr(logo_item, 'filename', None):
    # Get extension and create new file name
    _, ext = os.path.splitext(logo_item.filename)
    ext = ext.lower() if ext else ".jpg"
    uploadFileName = "abc" + ext

    # Create folder if not exists
    folder = os.path.join("C:/xampp/htdocs/College/html/ltr/upload/department", str(dept_id))
    if not os.path.exists(folder):
        os.makedirs(folder)

    filepath = os.path.join(folder, uploadFileName)

    # Save new file
    with open(filepath, "wb") as f:
        f.write(logo_item.file.read())

    # Delete old file if different
    if oldlogo and oldlogo != uploadFileName:
        oldpath = os.path.join(folder, oldlogo)
        if os.path.exists(oldpath):
            os.remove(oldpath)

    logo_name = uploadFileName
else:
    logo_name = oldlogo

# ----------------------------
# Update department in DB
# ----------------------------
query = """
UPDATE departmentmaster
SET DepartmentLogoImage=%s, DepartmentName=%s, DepartmentShortName=%s, DepartmentCode=%s
WHERE id=%s
"""
mycursor.execute(query, (logo_name, DepartmentName, DepartmentShortName, DepartmentCode, dept_id))
mydb.commit()

# ----------------------------
# Confirmation alert
# ----------------------------
print(f'''
<script>
    alert("Department Updated Successfully!");
    location.href="DepartmentList.py";
</script>
''')
