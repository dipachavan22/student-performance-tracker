#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import os
import shutil

cgitb.enable()
print("Content-Type:text/html\n")
# import header

form = cgi.FieldStorage()
syllabus_id = form.getvalue("id")

if not syllabus_id:
    print("<h3>Error: Syllabus ID missing!</h3>")
    # import footer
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

if "submit" in form:
    DepartmentName = form.getvalue("DepartmentName")
    YearName = form.getvalue("YearName")
    SemesterName = form.getvalue("SemesterName")
    DivisionName = form.getvalue("DivisionName")
    SubjectName = form.getvalue("SubjectName")
    fileitem = form["SyllabusImage"] if "SyllabusImage" in form else None

    # Correct check for uploaded file
    if fileitem is not None and hasattr(fileitem, "filename") and fileitem.filename:
        # Delete old file
        mycursor.execute("SELECT SyllabusImage FROM syllabusmaster WHERE id=%s", (syllabus_id,))
        row = mycursor.fetchone()
        if row:
            old_file = row[0]
            old_path = f"C:/xampp/htdocs/College/html/ltr/upload/syllabus/{syllabus_id}/{old_file}"
            if os.path.exists(old_path):
                os.remove(old_path)

        # Save new file
        upload_dir = f"C:/xampp/htdocs/College/html/ltr/upload/syllabus/{syllabus_id}/"
        os.makedirs(upload_dir, exist_ok=True)
        filename = os.path.basename(fileitem.filename)
        filepath = os.path.join(upload_dir, filename)
        with open(filepath, "wb") as f:
            shutil.copyfileobj(fileitem.file, f)

        mycursor.execute("""
            UPDATE syllabusmaster SET DepartmentName=%s, YearName=%s, SemesterName=%s,
            DivisionName=%s, SubjectName=%s, SyllabusImage=%s WHERE id=%s
        """, (DepartmentName, YearName, SemesterName, DivisionName, SubjectName, filename, syllabus_id))
    else:
        # Update DB without file
        mycursor.execute("""
            UPDATE syllabusmaster SET DepartmentName=%s, YearName=%s, SemesterName=%s,
            DivisionName=%s, SubjectName=%s WHERE id=%s
        """, (DepartmentName, YearName, SemesterName, DivisionName, SubjectName, syllabus_id))

    mydb.commit()
    print(f"""
    <script>
        alert('Syllabus ID {syllabus_id} updated successfully!');
        window.location.href = 'SyllabusMasterList.py';
    </script>
    """)
    # import footer
    exit()
