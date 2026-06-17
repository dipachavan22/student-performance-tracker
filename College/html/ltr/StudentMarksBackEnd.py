#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import sys

# Enable debugging
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

# -----------------------------
# Get form data
# -----------------------------
form = cgi.FieldStorage()
StudentName = form.getvalue("StudentName")
Department = form.getvalue("Department")
Year = form.getvalue("Year")
Semester = form.getvalue("Semester")
Division = form.getvalue("Division")
RollNo = form.getvalue("RollNo")
Subject = form.getvalue("Subject")
ObtainMarks = form.getvalue("ObtainMarks")
TotalMarks = form.getvalue("TotalMarks")   # ✅ Added
Status = form.getvalue("Status")           # ✅ Added

# -----------------------------
# Database connection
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
    mycursor = mydb.cursor()

    # -----------------------------
    # Insert Query
    # -----------------------------
    insert_query = """
        INSERT INTO studentmarks
        (StudentName, Department, Year, Semester, Division, RollNo, Subject, ObtainMarks, TotalMarks, Status, CreatedAt)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, NOW())
    """

    data = (StudentName, Department, Year, Semester, Division, RollNo, Subject, ObtainMarks, TotalMarks, Status)
    mycursor.execute(insert_query, data)
    mydb.commit()

    # -----------------------------
    # Success message
    # -----------------------------
    print("""
        <script>
            alert("Student marks uploaded successfully!");
            window.location.href = "StudentMarksList.py";
        </script>
    """)

except mysql.connector.Error as err:
    print(f"""
        <script>
            alert("Database Error: {str(err)}");
            window.history.back();
        </script>
    """)

finally:
    if 'mycursor' in locals():
        mycursor.close()
    if 'mydb' in locals() and mydb.is_connected():
        mydb.close()
