#!C:/Python310/python.exe
import cgi      # html support
import cgitb
cgitb.enable()
import http.cookies as Cookie
import sys
print("Content-Type:text/html\n")
sys.stdout.reconfigure(encoding='utf-8')
form=cgi.FieldStorage()
student_id=form.getvalue('id')
import mysql.connector
mydb=mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled="True",
    use_pure="True"
)
cursor=mydb.cursor(dictionary=True)
query=f"""SELECT id, FirstName, Photo FROM studentadd WHERE id={student_id}"""
# print(query)
# print(query)
cursor.execute(query)
student = cursor.fetchone()
if student:
    student_id = student["id"]
    student_name = student["FirstName"]
    student_photo = student.get("Photo", "student_photo.jpg")

    print(f"""
                <script>
                    localStorage.clear();
                    localStorage.setItem("id", '{student_id}');
                    localStorage.setItem("FirstName", '{student_name}');
                    localStorage.setItem("Photo", '{student_photo}');
                     localStorage.setItem("login_type", 'student');
                    alert('Student login successful!');
                    window.location.href='StudentPanel.py';
                </script> """)
else:
            print("Content-Type:text/html; charset=utf-8\n")
            print("<script>alert('❌ Invalid student credentials!'); window.history.back();</script>")


