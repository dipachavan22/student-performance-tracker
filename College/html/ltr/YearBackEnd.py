#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import sys
import html

cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')  # Support UTF-8 output

print("Content-Type:text/html\n")

form = cgi.FieldStorage()

# Get form values
YearName = form.getvalue("YearName")
Description = form.getvalue("Description")

# Simple validation
if not YearName or not Description:
    print(f"""
    <script>
        alert("Error: Year Name and Description are required!");
        location.href="yearmaster.py";
    </script>
    """)
    exit()

# Database connection
try:
    mydb = mysql.connector.connect(
        host="localhost",
        port="3306",
        user="",
        password="",
        database="college",  # Change to your DB name
        ssl_disabled=True,
        use_pure=True
    )
    mycursor = mydb.cursor()
    
    # Insert query using parameterized query to prevent SQL injection
    query = """
    INSERT INTO yearmaster (YearName, Description)
    VALUES (%s, %s)
    """
    mycursor.execute(query, (YearName, Description))
    mydb.commit()
    
    print(f"""
    <script>
        alert("Year added successfully!");
        location.href="YearList.py";  // Redirect to your list page
    </script>
    """)
    
except mysql.connector.Error as err:
    print(f"""
    <script>
        alert("Database Error: {html.escape(str(err))}");
        location.href="yearmaster.py";
    </script>
    """)
finally:
    if mycursor:
        mycursor.close()
    if mydb:
        mydb.close()
