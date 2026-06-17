#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector, sys, traceback

# Enable full debugging
cgitb.enable(display=True)
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type: text/html; charset=utf-8\n")

try:
    # -----------------------------
    # Get record ID
    # -----------------------------
    form = cgi.FieldStorage()
    id = form.getvalue("id")

    if not id:
        raise ValueError("Invalid record selected! ID is missing.")

    # -----------------------------
    # Connect to database
    # -----------------------------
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
    # Delete record
    # -----------------------------
    mycursor.execute("DELETE FROM studentlectureattendance WHERE id=%s", (id,))
    mydb.commit()

    print("<script>alert('Attendance record deleted successfully!');window.location.href='StudentLectureAttendanceList.py';</script>")

except Exception:
    # Show full traceback in browser
    print("<h3 style='color:red;'>An error occurred while deleting attendance:</h3>")
    print(f"<pre>{traceback.format_exc()}</pre>")

finally:
    if 'mycursor' in locals():
        mycursor.close()
    if 'mydb' in locals() and mydb.is_connected():
        mydb.close()
