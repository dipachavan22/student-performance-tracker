#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import sys, cgi, cgitb, os, mysql.connector, http.cookies as Cookie
import StudentHeader

# Enable debugging
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')

# -----------------------------
# Step 1: Get Student ID from URL
# -----------------------------
form = cgi.FieldStorage()
student_id = form.getvalue("id")

if not student_id:
    print("<h3 style='color:red; text-align:center;'>⚠️ Missing Student ID! Please go back to Dashboard.</h3>")
    sys.exit()

# -----------------------------
# Step 2: Connect to Database
# -----------------------------
try:
    db = mysql.connector.connect(
        host="localhost",
        user="",
        password="",
        database="college",
        ssl_disabled=True,
        use_pure=True
    )
    cur = db.cursor(dictionary=True)

    # Fetch Student Name
    cur.execute("SELECT CONCAT(FirstName, ' ', MiddleName, ' ', LastName) AS fullname FROM studentadd WHERE id=%s", (student_id,))
    student = cur.fetchone()

    if not student:
        print("<h3 class='text-danger text-center mt-4'>⚠️ Student not found!</h3>")
        sys.exit()

    student_name = student["fullname"]

    # Fetch Marks
    cur.execute("SELECT * FROM studentmarks WHERE StudentName=%s", (student_name,))
    marks = cur.fetchall()

except Exception as e:
    print(f"<h3 style='color:red;'>Database connection error: {e}</h3>")
    sys.exit()

# -----------------------------
# Step 3: Display Marks List (Responsive)
# -----------------------------
print(f"""
<div class="container mt-5 mb-5">
    <div class="card shadow-lg border-0 rounded-4">
        <div class="card-header bg-primary text-white text-center rounded-top-4">
            <h3>🧾 Student Marks</h3>
        </div>
        <div class="card-body p-3 p-md-4">

            <h5 class="text-center text-muted mb-4">{student_name}</h5>

            <div class="table-responsive"> <!-- ✅ Makes table scrollable on small screens -->
""")

if marks:
    print("""
                <table class="table table-bordered table-hover align-middle text-center">
                    <thead class="table-dark">
                        <tr>
                            <th>ID</th>
                            <th>Subject</th>
                            <th>Department</th>
                            <th>Year</th>
                            <th>Semester</th>
                            <th>Division</th>
                            <th>Roll No</th>
                            <th>Obtained Marks</th>
                            <th>Total Marks</th>
                            <th>Status</th>
                            <th>Date</th>
                        </tr>
                    </thead>
                    <tbody>
    """)
    for m in marks:
        print(f"""
                        <tr>
                            <td>{m['id']}</td>
                            <td>{m['Subject']}</td>
                            <td>{m['Department']}</td>
                            <td>{m['Year']}</td>
                            <td>{m['Semester']}</td>
                            <td>{m['Division']}</td>
                            <td>{m['RollNo']}</td>
                            <td><strong>{m['ObtainMarks']}</strong></td>
                            <td><strong>{m['TotalMarks']}</strong></td>
                            <td>{m['Status']}</td>
                            <td>{m['CreatedAt']}</td>
                        </tr>
        """)
    print("""
                    </tbody>
                </table>
    """)
else:
    print("<p class='text-center text-muted'>No marks available yet.</p>")

print(f"""
            </div> <!-- End table-responsive -->

            <div class="text-center mt-4">
                <a href="StudentPanel.py?id={student_id}" class="btn btn-secondary px-4">🔙 Back to Dashboard</a>
            </div>

        </div>
    </div>
</div>

<style>
/* ✅ Extra Mobile Styling */
@media (max-width: 576px) {{
    .card-header h3 {{
        font-size: 1.2rem;
    }}
    .btn {{
        font-size: 0.9rem;
        padding: 8px 16px;
    }}
    table {{
        font-size: 0.85rem;
    }}
}}
</style>
""")

import StudentFooter

# -----------------------------
# Step 4: Cleanup
# -----------------------------
try:
    cur.close()
    db.close()
except:
    pass
