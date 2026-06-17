#!C:/Python310/python.exe
import cgi      # html support
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")
import mysql.connector
# Get ID from URL
form = cgi.FieldStorage()
# print(form)
subject_id = form.getvalue("id")
print(subject_id)
if subject_id:
    try:
        # Connect to Database
        mydb = mysql.connector.connect(
            host="localhost",
            user="",
            password="",
            database="college",  
            ssl_disabled="True",
            use_pure="True"
        )
        cur = mydb.cursor()

        # Check if record exists
        cur.execute("SELECT * FROM subjectmaster WHERE id=%s", (subject_id,))
        record = cur.fetchone()

        if record:
            # Delete the record
            cur.execute("DELETE FROM subjectmaster WHERE id=%s", (subject_id,))
            mydb.commit()
            print("""
                <script>
                    alert('Subject Deleted Successfully!');
                    window.location.href='SubjectMasterList.py';
                </script>
            """)
        else:
            print("""
                <script>
                    alert(' Record not found!');
                    window.location.href='SubjectMasterList.py';
                </script>
            """)

        cur.close()
        mydb.close()

    except mysql.connector.Error as err:
        print(f"""
            <script>
                alert('Database Error: {err}');
                window.location.href='SubjectMasterList.py';
            </script>
        """)
else:
    print("""
        <script>
            alert(' Invalid Request: Missing Subject ID!');
            window.location.href='SubjectMasterList.py';
        </script>
    """)
