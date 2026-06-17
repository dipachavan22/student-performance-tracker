#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
cgitb.enable()
# print("Content-Type:text/html\n") #use as value of p tag and read html tags 
import InstituteHeader
# After importing HODHeader, we can access its faculty data if you expose it
try:
    first_name = InstituteHeader.faculty_data['FirstName'] if InstituteHeader.faculty_data else "Guest"
except:
    first_name = "Guest"

print("""
      <!-- Bootstrap & Animations -->
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
    <style>
        body {
            background-color: #f8f9fa;
        }
        .welcome-container {
            min-height: 80vh;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            text-align: center;
            animation: fadeIn 2s ease-in-out;
        }
        h1 {
            color: #001d62;
            font-weight: bold;
            font-size: 3rem;
            animation: slideDown 1.5s ease-in-out;
        }
        h2 {
            color: #001d62;
            font-style: italic;
            animation: slideUp 1.5s ease-in-out;
        }
        @keyframes slideDown {
            0% { transform: translateY(-50px); opacity: 0; }
            100% { transform: translateY(0); opacity: 1; }
        }
        @keyframes slideUp {
            0% { transform: translateY(50px); opacity: 0; }
            100% { transform: translateY(0); opacity: 1; }
        }
        @keyframes fadeIn {
            from { opacity: 0; }
            to { opacity: 1; }
        }
    </style>
</head>
<!-- ============================================================== -->
<!-- Page wrapper  -->
<!-- ============================================================== -->
<div class="page-wrapper">
    <div class="container-fluid">
        <!-- Centered Welcome Section -->
        <div class="welcome-container">
""")

print(f"""
            <h1>WELCOME {first_name.upper()}</h1>
            <br>
            <h2><i>TO INSTITUTE PANEL</i></h2>
""")

print("""
        </div>
    </div>
</div>

<!-- ============================================================== -->
<!-- End Wrapper -->
<!-- ============================================================== -->

<!-- Scripts -->
<script src="https://code.jquery.com/jquery-3.6.0.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
""")
import footer
