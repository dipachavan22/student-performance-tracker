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
DepartmentName = form.getvalue("DepartmentName")
DepartmentShortName = form.getvalue("DepartmentShortName")
DepartmentCode = form.getvalue("DepartmentCode")

# Uploaded file
if "DepartmentLogoImage" not in form:
    print('<h3>Error: No file uploaded!</h3>')
    exit()

fi = form["DepartmentLogoImage"]

# Extract extension and rename file
_, ext = os.path.splitext(fi.filename)
ext = ext.lower()

# Optional: only allow image extensions
if ext not in ['.jpg', '.jpeg', '.png', '.gif']:
    print(f"<h3>Error: Invalid file type '{ext}'. Only images are allowed!</h3>")
    exit()

uploadFileName = 'abc' + ext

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
mycursor = mydb.cursor()

# Insert into departmentmaster table
query = """
INSERT INTO departmentmaster (DepartmentLogoImage, DepartmentName, DepartmentShortName, DepartmentCode)
VALUES (%s, %s, %s, %s)
"""
mycursor.execute(query, (uploadFileName, DepartmentName, DepartmentShortName, DepartmentCode))
mydb.commit()

# Get inserted department ID
dept_id = mycursor.lastrowid

# ----------------------------
# Create folder and save file
# ----------------------------
upload_dir = f"C:/xampp/htdocs/College/html/ltr/upload/department/{dept_id}"
os.makedirs(upload_dir, exist_ok=True)

file_path = os.path.join(upload_dir, uploadFileName)
with open(file_path, "wb") as f:
    f.write(fi.file.read())

# ----------------------------
# Redirect to Department List
# ----------------------------
print(f'''
<script>
alert("Department added successfully!");
location.href="DepartmentList.py";
</script>
''')
