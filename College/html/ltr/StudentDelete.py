#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import sys
import os
import shutil  # ✅ for deleting folders

# Enable debugging
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

# -----------------------------
# Get Student ID
# -----------------------------
form = cgi.FieldStorage()
student_id = form.getvalue("id")

if not student_id:
    print("<h3 style='color:red;'>Error: No student ID provided!</h3>")
    sys.exit()

# -----------------------------
# Database Connection
# -----------------------------
try:
    mydb = mysql.connector.connect(
        host="localhost",
        user="",
        password="",
        database="college",
        ssl_disabled=True,
        use_pure=True
    )
    mycursor = mydb.cursor(dictionary=True)

    # -----------------------------
    # Check if student exists
    # -----------------------------
    mycursor.execute("SELECT id FROM studentadd WHERE id = %s", (student_id,))
    student = mycursor.fetchone()

    if not student:
        print("<script>alert('❌ Student not found!'); window.location.href='StudentList.py';</script>")
        sys.exit()

    # -----------------------------
    # Delete student record
    # -----------------------------
    mycursor.execute("DELETE FROM studentadd WHERE id = %s", (student_id,))
    mydb.commit()

    # -----------------------------
    # Delete student's upload folder (photo + QR)
    # -----------------------------
    student_folder = os.path.join(r"C:\xampp\htdocs\College\html\ltr\upload\student", str(student_id))
    if os.path.exists(student_folder):
        shutil.rmtree(student_folder)  # ✅ delete entire folder safely

    print("""
        <script>
            alert('✅ Student deleted successfully (including photo & QR)!');
            window.location.href = 'StudentList.py';
        </script>
    """)

except Exception as e:
    print(f"<h3 style='color:red;'>Error: {str(e)}</h3>")

finally:
    if 'mycursor' in locals():
        mycursor.close()
    if 'mydb' in locals() and mydb.is_connected():
        mydb.close()
