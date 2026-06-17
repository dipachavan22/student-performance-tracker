#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector
cgitb.enable()

#print("Content-Type:text/html\n")

form = cgi.FieldStorage()
student_id = form.getvalue('student_id')  # may be None first time

import StudentHeader  # ✅ unchanged

con = mysql.connector.connect(
    host='localhost', user='', password='', database='college'
)
cur = con.cursor()

# ❗ If student_id not received yet, reload page with ID from localStorage
if not student_id:
    print("""
    <script>
      let sid = localStorage.getItem("id");
      if (sid) {
        window.location.href = "InquiryListStudent.py?student_id=" + sid;
      } else {
        alert("Student ID not found. Please login again.");
      }
    </script>
    """)
    exit()

# --- Now student_id is guaranteed ---
cur.execute(
    "SELECT title, message, status, created_at FROM inquiries WHERE student_id=%s ORDER BY id asc",
    (student_id,)
)
rows = cur.fetchall()

print("""
<div class='container mt-5'>
  <h3>My Inquiries</h3>

  <table class='table table-bordered'>
    <tr>
      <th>Title</th>
      <th>Message</th>
      <th>Status</th>
      <th>Date</th>
    </tr>
""")

for r in rows:
    print(f"""
    <tr>
      <td>{r[0]}</td>
      <td>{r[1]}</td>
      <td>{r[2]}</td>
      <td>{r[3]}</td>
    </tr>
    """)

print(f"""
  </table>

  <!-- ✅ Go Back Button -->
  <div class="text-center mt-4">
    <a href="StudentPanel.py?id={student_id}" class="btn btn-secondary px-4">
      ⬅ Go Back
    </a>
  </div>

</div>
""")
