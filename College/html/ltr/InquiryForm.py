#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb
cgitb.enable()

#print("Content-Type:text/html; charset=utf-8\n")

form = cgi.FieldStorage()

# ✅ URL मधून id घ्या
student_id = form.getvalue("id")

if not student_id:
    print("""
    <script>
      alert("Student ID missing. Please login again.");
      window.location.href="StudentLogin.py";
    </script>
    """)
    exit()

import StudentHeader  # as it is

print(f"""
<div class='container mt-5' style='max-width:600px;'>
<h3 class='mb-4'>Submit Inquiry</h3>

<form method='post' action='InquiryInsert.py'>
  <input type='hidden' name='student_id' value='{student_id}'>

  <div class='mb-3'>
    <label>Title</label>
    <input type='text' name='title' class='form-control' required>
  </div>

  <div class='mb-3'>
    <label>Message</label>
    <textarea name='message' class='form-control' rows='4' required></textarea>
  </div>

  <button class='btn btn-primary w-100'>Submit</button>

</form>
 <!-- ✅ Go Back Button -->
  <div class="text-center mt-4">
    <a href="StudentPanel.py?id={student_id}" class="btn btn-secondary px-4">
      ⬅ Go Back
    </a>
  </div>
</div>
""")
