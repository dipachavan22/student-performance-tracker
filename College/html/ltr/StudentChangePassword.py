#!C:/Python310/python.exe
# -*- coding: utf-8 -*-

import sys, cgi, cgitb, mysql.connector
import StudentHeader


cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')

#print("Content-Type:text/html; charset=utf-8\n")

# -----------------------------
# Get Student ID (URL or POST)
# -----------------------------
form = cgi.FieldStorage()
student_id = form.getvalue("id") or form.getvalue("student_id")

if not student_id:
    print("<h3 style='color:red;text-align:center;'>⚠️ Missing Student ID! Please login again.</h3>")
    sys.exit()

# -----------------------------
# Database Connection
# -----------------------------
try:
    db = mysql.connector.connect(
        host="localhost",
        user="",
        password="",
        database="college"
    )
    cursor = db.cursor(dictionary=True)
except Exception as e:
    print(f"<h3 style='color:red;'>Database error: {e}</h3>")
    sys.exit()

# -----------------------------
# Handle Form Submission
# -----------------------------
old_pass = form.getvalue("old_pass")
new_pass = form.getvalue("new_pass")
confirm_pass = form.getvalue("confirm_pass")

if old_pass and new_pass and confirm_pass:

    cursor.execute("SELECT Password FROM studentadd WHERE id=%s", (student_id,))
    result = cursor.fetchone()

    if result and result["Password"] == old_pass:
        if new_pass == confirm_pass:
            cursor.execute(
                "UPDATE studentadd SET Password=%s WHERE id=%s",
                (new_pass, student_id)
            )
            db.commit()

            print(f"""
            <script>
                alert("✅ Password updated successfully!");
                window.location.href="StudentProfile.py?id={student_id}";
            </script>
            """)
        else:
            print("""
            <script>
                alert("❌ New Password and Confirm Password do not match!");
                window.history.back();
            </script>
            """)
    else:
        print("""
        <script>
            alert("❌ Incorrect old password!");
            window.history.back();
        </script>
        """)

# -----------------------------
# Display Password Change Form
# -----------------------------
else:
    print(f"""
    <div class="container mt-5">
      <div class="card shadow-lg mx-auto" style="max-width:600px;">
        <div class="card-header bg-primary text-white text-center">
          <h3>🔐 Change Password</h3>
        </div>
        <div class="card-body">

          <form method="post" action="StudentChangePassword.py">
            <input type="hidden" name="student_id" value="{student_id}">

            <div class="mb-3">
              <label>Old Password</label>
              <input type="password" name="old_pass" class="form-control" required>
            </div>

            <div class="mb-3">
              <label>New Password</label>
              <input type="password" name="new_pass" class="form-control" required>
            </div>

            <div class="mb-3">
              <label>Confirm New Password</label>
              <input type="password" name="confirm_pass" class="form-control" required>
            </div>

            <div class="text-center">
              <button type="submit" class="btn btn-success">✅ Update</button>
              <a href="StudentPanel.py?id={student_id}" class="btn btn-secondary">🔙 Back</a>
            </div>

          </form>

        </div>
      </div>
    </div>
    """)

# -----------------------------
# Close DB
# -----------------------------
cursor.close()
db.close()
import StudentFooter