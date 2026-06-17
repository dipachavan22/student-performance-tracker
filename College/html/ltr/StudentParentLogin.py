#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import sys, os
import http.cookies as Cookie

# Ensure correct output encoding
sys.stdout.reconfigure(encoding='utf-8')

# -----------------------------
# Check existing login cookies
# -----------------------------
cookie = Cookie.SimpleCookie(os.environ.get("HTTP_COOKIE"))
student_id = cookie.get("student_id")
parent_id = cookie.get("parent_id")

# Redirect if already logged in
if student_id:
    print("Status: 302 Found")
    print("Location: StudentHome.py\n")
    sys.exit()
elif parent_id:
    print("Status: 302 Found")
    print("Location: ParentHome.py\n")
    sys.exit()

# -----------------------------
# Print login form
# -----------------------------
print("Content-Type:text/html; charset=utf-8\n")

print("""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>🎓 Student / Parent Login</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">

<style>
body {
  background: #eef2f7;
  font-family: 'Poppins', sans-serif;
}
.container {
  max-width: 480px;
  margin-top: 80px;
  background: #fff;
  padding: 40px;
  border-radius: 15px;
  box-shadow: 0 6px 15px rgba(0,0,0,0.2);
}
h3 {
  color: #001d62;
  font-weight: bold;
  text-align: center;
}
.btn-primary {
  background-color: #001d62;
  border: none;
}
.btn-primary:hover {
  background-color: #0033aa;
}
.alert {
  margin-top: 20px;
}
</style>
</head>

<body>
<div class="container">
  <h3>🎓 Student / Parent Login</h3>
  <form method="post" action="StudentParentLoginAction.py" class="mt-4" id="loginForm">
    
    <div class="mb-3">
      <label class="form-label">Login As:</label>
      <select id="loginType" name="login_type" class="form-select" required onchange="toggleFields(this.value)">
        <option value="">-- Select --</option>
        <option value="student">Student</option>
        <option value="parent">Parent</option>
      </select>
    </div>

    <!-- Student Login Fields -->
    <div id="student-fields" style="display:none;">
      <div class="mb-3">
        <label>First Name</label>
        <input type="text" name="FirstName" id="FirstName" class="form-control" placeholder="Enter First Name" />
      </div>
      <div class="mb-3">
        <label>Password</label>
        <input type="password" name="Password" id="Password" class="form-control" placeholder="Enter Password" />
      </div>
    </div>

    <!-- Parent Login Fields -->
    <div id="parent-fields" style="display:none;">
      <div class="mb-3">
        <label>Last 4 digits of Aadhar</label>
        <input type="text" name="ParentAadharNo" id="ParentAadharNo" maxlength="4"
               class="form-control" placeholder="Enter last 4 digits" />
      </div>
    </div>

    <div class="text-center">
      <button type="submit" class="btn btn-primary px-4">Login</button>
    </div>
  </form>
</div>

<script>
document.addEventListener('DOMContentLoaded', function() {
  // Ensure all fields disabled initially
  document.getElementById('FirstName').disabled = true;
  document.getElementById('Password').disabled = true;
  document.getElementById('ParentAadharNo').disabled = true;
});

function toggleFields(type) {
  const studentDiv = document.getElementById('student-fields');
  const parentDiv = document.getElementById('parent-fields');
  const fname = document.getElementById('FirstName');
  const pwd = document.getElementById('Password');
  const aadhar = document.getElementById('ParentAadharNo');

  if (type === 'student') {
    studentDiv.style.display = 'block';
    parentDiv.style.display = 'none';
    fname.disabled = false; fname.required = true;
    pwd.disabled = false; pwd.required = true;
    aadhar.disabled = true; aadhar.required = false;
    fname.focus();
  } else if (type === 'parent') {
    studentDiv.style.display = 'none';
    parentDiv.style.display = 'block';
    aadhar.disabled = false; aadhar.required = true;
    fname.disabled = true; fname.required = false;
    pwd.disabled = true; pwd.required = false;
    aadhar.focus();
  } else {
    studentDiv.style.display = 'none';
    parentDiv.style.display = 'none';
    fname.disabled = pwd.disabled = aadhar.disabled = true;
    fname.required = pwd.required = aadhar.required = false;
  }
}
</script>
</body>
</html>
""")
