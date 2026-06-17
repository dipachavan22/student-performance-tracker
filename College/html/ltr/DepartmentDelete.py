#!C:/Python310/python.exe
import cgi
import cgitb
import mysql.connector
import os
import shutil

cgitb.enable()
print("Content-Type:text/html\n")

# Get department ID from URL
form = cgi.FieldStorage()
dept_id = form.getvalue("id")

if not dept_id:
    print("<h3>Error: No Department ID provided!</h3>")
    exit()

# DB connection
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

# Delete department record
try:
    # Optional: get image filename before delete
    mycursor.execute(f"SELECT DepartmentLogoImage FROM departmentmaster WHERE id={dept_id}")
    data = mycursor.fetchone()
    
    mycursor.execute(f"DELETE FROM departmentmaster WHERE id={dept_id}")
    mydb.commit()
    
    # Delete department folder and files
    upload_dir = f"C:/xampp/htdocs/College/html/ltr/upload/department/{dept_id}"
    if os.path.exists(upload_dir):
        shutil.rmtree(upload_dir)

    print(f"""
    <script>
        alert("Department deleted successfully!");
        location.href="DepartmentList.py";
    </script>
    """)
except Exception as e:
    print(f"<h3>Error deleting department: {e}</h3>")
