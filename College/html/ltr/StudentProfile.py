#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import sys
import cgi
import cgitb
import mysql.connector
import os
import http.cookies as Cookie
import StudentHeader

# Enable error reporting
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
# Fetch student record from DB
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
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM studentadd WHERE id = %s", (student_id,))
    student = cursor.fetchone()

    if not student:
        print("<h3 class='text-danger text-center mt-4'>⚠️ Student record not found!</h3>")
        sys.exit()

except Exception as e:
    print(f"<h3 style='color:red;text-align:center;'>Error connecting database: {e}</h3>")
    sys.exit()

# -----------------------------
# File Paths (Profile + QR)
# -----------------------------
photo_path = f"../ltr/upload/student/{student['id']}/{student['Photo']}" if student.get("Photo") else "../ltr/upload/student/default.jpg"
qr_path = f"../ltr/upload/student/{student['id']}/{student['QRPhoto']}" if student.get("QRPhoto") else None

# -----------------------------
# Display Profile Page
# -----------------------------
print(f"""
<div class="container mt-5">
    <div class="card shadow-lg border-0 rounded-4 mx-auto" style="max-width: 850px;">
        <div class="card-header text-center bg-primary text-white rounded-top-4 py-3">
            <h3>👤 Student Profile</h3>
        </div>
        <div class="card-body p-4">
            <div class="text-center mb-4">
                <img src="{photo_path}" 
                     alt="Profile" 
                     class="rounded-circle border border-3 border-primary"
                     style="width:130px;height:130px;object-fit:cover;">
                <h4 class="mt-3">{student['FirstName']} {student['MiddleName']} {student['LastName']}</h4>
                <p class="text-muted mb-1">{student['SelectDepartmentName']}</p>
                <p class="text-muted">🎓 {student['SelectYear']} Year | 🏫 Division {student['SelectDivision']}</p>
            </div>

            <table class="table table-striped table-bordered">
                <tr><th>ID</th><td>{student['id']}</td></tr>
                <tr><th>Full Name</th><td>{student['FirstName']} {student['MiddleName']} {student['LastName']}</td></tr>
                <tr><th>Gender</th><td>{student['Gender']}</td></tr>
                <tr><th>Date of Birth</th><td>{student['DateOfBirth']}</td></tr>
                <tr><th>Roll No</th><td>{student['RolINo']}</td></tr>
                <tr><th>Address</th><td>{student['Street']}, {student['City']} - {student['Pin Code']}</td></tr>
                <tr><th>Created At</th><td>{student['created_at']}</td></tr>
            </table>

            <!-- ✅ QR Code Section -->
            <div class="text-center mt-5">
                <h5 class="text-primary mb-3">📱 Your QR Code</h5>
""")

# Show QR code image and download link only if it exists
if qr_path:
    print(f"""
                <img src="{qr_path}" alt="QR Code" 
                     class="border border-2 border-secondary rounded-3 p-2"
                     style="width:150px;height:150px;">
                <div class="mt-3">
                    <a href="{qr_path}" download class="btn btn-success px-4 py-2">
                        ⬇️ Download QR Code
                    </a>
                </div>
    """)
else:
    print("""<p class="text-danger">⚠️ QR Code not available for this student.</p>""")

print(f"""
            </div>

            <div class="text-center mt-4">
                <a href="StudentPanel.py" class="btn btn-secondary px-4">🏠 Back to Dashboard</a>
            </div>
        </div>
    </div>
</div>
""")

# -----------------------------
# Footer
# -----------------------------
print("</div>")  # closing main container from StudentHeader
import StudentFooter

# -----------------------------
# Cleanup
# -----------------------------
try:
    cursor.close()
    db.close()
except:
    pass
