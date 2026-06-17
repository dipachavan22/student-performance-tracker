#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import sys, cgitb
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')

print("Content-Type:text/html; charset=utf-8\n")
print("""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>🎓 Student Portal</title>

<!-- ✅ Bootstrap CSS -->
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/animate.css/4.1.1/animate.min.css"/>


<style>
body {
  background: #f9f9ff;
  font-family: 'Poppins', sans-serif;
  margin: 0;
  padding: 0;
}
.navbar {
  background: linear-gradient(135deg, #6a11cb, #2575fc);
  box-shadow: 0 3px 15px rgba(0,0,0,0.2);
}
.navbar-brand {
  color: #fff !important;
  font-weight: 600;
  font-size: 1.5rem;
}
.navbar-brand:hover {
  color: #ffda79 !important;
}

/* Profile section */
.profile-area {
  margin-left: auto;
  display: flex;
  align-items: center;
  position: relative;
}
.profile-area img {
  width: 45px;
  height: 45px;
  border-radius: 50%;
  border: 2px solid #fff;
  margin-right: 8px;
  object-fit: cover;
  transition: all 0.3s ease;
}
.profile-area img:hover {
  transform: scale(1.1);
}

/* ✅ Custom dropdown menu styling */
.custom-menu {
  display: none;
  position: absolute;
  right: 0;
  top: 55px;
  background: linear-gradient(135deg, #2575fc, #6a11cb);
  border-radius: 10px;
  box-shadow: 0 5px 15px rgba(0,0,0,0.2);
  padding: 10px 0;
  min-width: 180px;
  z-index: 1000;
}
.custom-menu a {
  display: block;
  color: white;
  text-decoration: none;
  padding: 10px 20px;
  transition: 0.2s;
}
.custom-menu a:hover {
  background-color: rgba(255,255,255,0.15);
}
.custom-menu hr {
  border-color: rgba(255,255,255,0.2);
  margin: 5px 0;
}
</style>
</head>
<body>

<!-- ✅ Navbar -->
<nav class="navbar navbar-expand-lg px-4">
  <a class="navbar-brand" href="#">🎓 Student Portal</a>

  <div class="profile-area position-relative">
    <div id="profileBtn" class="d-flex align-items-center text-white" style="cursor:pointer;">
      <img id="userPhoto" src="../ltr/upload/student/<student_id>/photo.png" alt="Profile">
      <span id="uname" class="fw-semibold ms-2">Loading...</span>
      <span class="ms-1">▼</span>
    </div>

    <!-- ✅ Custom dropdown menu -->
    <div id="customMenu" class="custom-menu">
      <a id="profileLink" href="#">👤 Profile</a>
      <a id="changePwdLink" href="#">🔑 Change Password</a>
      <hr>
      <a id="logoutLink" href="StudentParentLogout.py">🚪 Logout</a>
    </div>
  </div>
</nav>

<script>
// ✅ Toggle custom dropdown
const profileBtn = document.getElementById('profileBtn');
const customMenu = document.getElementById('customMenu');

profileBtn.addEventListener('click', () => {
  customMenu.style.display =
    customMenu.style.display === 'block' ? 'none' : 'block';
});

document.addEventListener('click', (e) => {
  if (!profileBtn.contains(e.target) && !customMenu.contains(e.target)) {
    customMenu.style.display = 'none';
  }
});

// --- Load student info from localStorage ---
let uname = localStorage.getItem("FirstName");
let uphoto = localStorage.getItem("Photo");  // only filename (e.g., "photo.png")
let uid = localStorage.getItem("id");

if (uname) document.getElementById("uname").innerText = uname;

// ✅ Construct correct photo path
if (uphoto && uid) {
  // Example: ../ltr/upload/student/1/photo.png
  document.getElementById("userPhoto").src = `../ltr/upload/student/${uid}/${uphoto}`;
} else {
  // Default fallback
  document.getElementById("userPhoto").src = "../ltr/upload/student/default.jpg";
}

// --- Set links with ID ---
if (uid) {
  document.getElementById("profileLink").href = `StudentProfile.py?id=${uid}`;
  document.getElementById("changePwdLink").href = `StudentChangePassword.py?id=${uid}`;
}
</script>

""")
