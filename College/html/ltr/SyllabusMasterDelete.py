#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import os
import header
cgitb.enable()
print("Content-Type: text/html\n")

# ----------------------------
# Get ID from query string
# ----------------------------
form = cgi.FieldStorage()
syllabus_id = form.getvalue("id")

if not syllabus_id:
    print("<h3>Error: No syllabus ID provided!</h3>")
    exit()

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

# ----------------------------
# Delete the syllabus record
# ----------------------------
try:
    # Optional: first get the filename to delete the file too
    mycursor.execute("SELECT SyllabusImage FROM syllabusmaster WHERE id=%s", (syllabus_id,))
    row = mycursor.fetchone()
    if row:
        file_name = row[0]
        file_path = f"C:/xampp/htdocs/College/html/ltr/upload/syllabus/{syllabus_id}/{file_name}"
        if os.path.exists(file_path):
            os.remove(file_path)
    
    # Delete the database record
    mycursor.execute("DELETE FROM syllabusmaster WHERE id=%s", (syllabus_id,))
    mydb.commit()
    
    # Optional: remove the folder if empty
    folder_path = f"C:/xampp/htdocs/College/html/ltr/upload/syllabus/{syllabus_id}/"
    if os.path.exists(folder_path) and not os.listdir(folder_path):
        os.rmdir(folder_path)

    print(f"""
    <script>
        alert('Syllabus ID {syllabus_id} deleted successfully!');
        window.location.href = 'SyllabusMasterList.py';
    </script>
    """)
except Exception as e:
    print(f"<h3>Error deleting syllabus: {str(e)}</h3>")
    import footer
