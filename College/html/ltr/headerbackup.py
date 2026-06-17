#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import sys
import os
import cgitb
import mysql.connector
import http.cookies as Cookie

cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')

# -----------------------------
# STEP 1: Check login cookies
# -----------------------------
cookie = Cookie.SimpleCookie()
cookie.load(os.environ.get("HTTP_COOKIE", ""))

student_cookie = cookie.get("student_id")
login_type_cookie = cookie.get("login_type")

if not student_cookie or not login_type_cookie:
    print("Content-Type:text/html\n")
    print("""
        <script>
            alert('⚠️ Please login first!');
            window.location.href='StudentParentLogin.py';
        </script>
    """)
    sys.exit()

user_id = student_cookie.value
login_type = login_type_cookie.value

# -----------------------------
# STEP 2: Fetch student info
# -----------------------------
try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="college",
        ssl_disabled=True,
        use_pure=True
    )
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT id, FirstName, Photo FROM studentadd WHERE id=%s", (user_id,))
    student = cursor.fetchone()

    if not student:
        print("Content-Type:text/html\n")
        print("""
            <script>
                alert('⚠️ Invalid record. Please login again.');
                window.location.href='LoginPage.html';
            </script>
        """)
        sys.exit()

    student_name = student["FirstName"]
    student_photo = student["Photo"] if student["Photo"] else "default.png"

except Exception as e:
    print("Content-Type:text/html\n")
    print(f"<h3 style='color:red;'>Database Error: {e}</h3>")
    sys.exit()

# -----------------------------
# STEP 3: Print Header HTML
# -----------------------------
print("Content-Type:text/html; charset=utf-8\n")
print(f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>🎓 Student Portal</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600&display=swap" rel="stylesheet">

<style>
    body {{
        background: #f9f9ff;
        font-family: 'Poppins', sans-serif;
    }}

    /* Navbar */
    .navbar {{
        background: linear-gradient(135deg, #6a11cb, #2575fc);
        box-shadow: 0 3px 15px rgba(0,0,0,0.2);
    }}
    .navbar-brand {{
        color: #fff !important;
        font-weight: 600;
        font-size: 1.5rem;
        letter-spacing: 0.5px;
    }}
    .navbar-brand:hover {{
        color: #ffda79 !important;
    }}

    .profile-area {{
        margin-left: auto;
    }}
    .profile-area img {{
        width: 45px;
        height: 45px;
        border-radius: 50%;
        border: 2px solid #fff;
        margin-right: 8px;
        transition: all 0.3s ease;
    }}
    .profile-area img:hover {{
        transform: scale(1.1);
        box-shadow: 0 0 8px #fff;
    }}
    .dropdown-menu {{
        background: linear-gradient(135deg, #2575fc, #6a11cb);
        color: white;
        border: none;
        box-shadow: 0 4px 10px rgba(0,0,0,0.2);
    }}
    .dropdown-menu a {{
        color: white;
        font-weight: 500;
    }}
    .dropdown-menu a:hover {{
        background-color: rgba(255,255,255,0.1);
    }}
</style>
</head>
<body>

<nav class="navbar navbar-expand-lg px-4">
    <a class="navbar-brand" href="#">🎓 Student Portal</a>
    <div class="profile-area dropdown">
        <a href="#" class="dropdown-toggle text-white d-flex align-items-center text-decoration-none" data-bs-toggle="dropdown">
            <img src="../ltr/upload/student/{student_photo}" alt="Profile"> {student_name}
        </a>
        <ul class="dropdown-menu dropdown-menu-end">
            <li><a class="dropdown-item" href="StudentProfile.py?id={user_id}">👤 Profile</a></li>
""")

if login_type == "student":
    print("""<li><a class="dropdown-item" href="StudentChangePassword.py">🔑 Change Password</a></li>""")

print("""
            <li><hr class="dropdown-divider"></li>
            <li><a class="dropdown-item" href="StudentParentLogout.py">🚪 Logout</a></li>
        </ul>
    </div>
</nav>

<div class="container text-center mt-5">
""")
