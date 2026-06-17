#!C:/Python310/python.exe
import cgi
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")

print("""
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Vidyapeeth Institute Login</title>
  <!-- Bootstrap CSS -->
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">

  <style>
    body { background: #f5f6fa; font-family: 'Segoe UI', sans-serif; margin: 0; padding: 0; }
    header { background-color:#001d62; color: white; height: 120px; display: flex; justify-content: center; align-items: center; position: relative; box-shadow: 0 4px 8px rgba(0,0,0,0.2); }
    header img { height: 110px; width: 150px; object-fit: contain; position: absolute; left: 30px; padding: 8px; box-shadow: 0 2px 5px rgba(0,0,0,0.2); }
    header h1 { font-weight: bold; letter-spacing: 2px; margin: 0; text-transform: uppercase; text-align: center; }
    .login-container { max-width: 400px; margin: 80px auto; background: white; padding: 35px; border-radius: 12px; box-shadow: 0 0 15px rgba(0,0,0,0.1); }
    .login-container h2 { text-align: center; margin-bottom: 25px; color: #001d62; font-weight: bold; }
    button.btn { background-color: #001d62; border: none; }
    button.btn:hover { background-color: #002244; }
    @media (max-width: 768px) { header { flex-direction: column; height: auto; padding: 20px; } header img { position: static; margin-bottom: 10px; } }
  </style>
</head>
<body>

  <header>
    <img src="/College/html/ltr/image/collegelogo.png" alt="Logo">
    <h1>Vidyapeeth Institute of Technology </h1>
  </header>

  <div class="login-container">
    <h2>Login</h2>
    <form action="AdminLoginBackend.py" method="post">
      <div class="mb-3">
        <label for="username" class="form-label fw-semibold">User Name</label>
        <input type="text" class="form-control" id="username" name="UserName" placeholder="Enter your username" required>
      </div>

      <div class="mb-3">
        <label for="phone" class="form-label fw-semibold">Phone Number</label>
        <input type="text" class="form-control" id="phone" name="Phone" placeholder="Enter your phone number" required>
      </div>

      <div class="mb-3">
        <label for="password" class="form-label fw-semibold">Password</label>
        <input type="password" class="form-control" id="password" name="Password" placeholder="Enter your password" required>
      </div>

      <div class="mb-3">
        <label for="role" class="form-label fw-semibold">Role</label>
        <select id="role" class="form-select" name="Role" required>
          <option value="" selected disabled>Select Role</option>
          <option>Institute</option>
          <option>HOD</option>
          <option>Faculties</option>
        </select>
      </div>

      <div class="d-grid">
        <button type="submit" class="btn btn-primary">Login</button>
      </div>
    </form>
  </div>

  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
""")
