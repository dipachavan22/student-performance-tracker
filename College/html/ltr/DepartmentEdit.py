#!C:/Python310/python.exe
import cgi
import cgitb
import mysql.connector
import os

cgitb.enable()
print("Content-Type:text/html\n")

form = cgi.FieldStorage()
dept_id = form.getvalue('id')

if not dept_id:
    print("<h3>Error: No Department ID provided!</h3>")
    exit()

# DB connection
mydb = mysql.connector.connect(
    host="localhost",
    port="3306",
    user="",
    password="",
    database="college",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor()

# Fetch current department data
mycursor.execute(f"SELECT * FROM departmentmaster WHERE id={dept_id}")
data = mycursor.fetchone()
if not data:
    print("<h3>Error: Department not found!</h3>")
    exit()

import InstituteHeader

print(f"""
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-5 align-self-center">
                <h4 class="page-title">Edit Department</h4>
                <div class="d-flex align-items-center">
                    <nav aria-label="breadcrumb">
                        <ol class="breadcrumb">
                            <li class="breadcrumb-item"><a href="#">Home</a></li>
                            <li class="breadcrumb-item active" aria-current="page">Edit Department</li>
                        </ol>
                    </nav>
                </div>
            </div>
        </div>
    </div>

    <div class="container-fluid">
        <div class="row">
            <div class="col-12">
                <div class="card">
                    <div class="card-body">
                        <h4 class="card-title">Department Form</h4>
                        <form class="m-t-30" action="DepartmentUpdate.py" method="POST" enctype="multipart/form-data">
                            <div class="form-group">
                                <label for="id">ID</label>
                                <input type="number" class="form-control" id="id" name="id" value="{data[0]}" readonly>
                            </div>

                            <div class="form-group">
                                <label for="DepartmentLogoImage">Logo</label><br>
                                <img src="/College/html/ltr/upload/department/{data[0]}/{data[3]}" width="120" height="100"><br><br>
                                <input type="file" class="form-control" id="DepartmentLogoImage" name="DepartmentLogoImage">
                                <input type="hidden" name="oldlogo" value="{data[1]}">
                            </div>

                            <div class="form-group">
                                <label for="DepartmentName">Department Name</label>
                                <input type="text" class="form-control" id="DepartmentName" name="DepartmentName" value="{data[2]}" required>
                            </div>

                            <div class="form-group">
                                <label for="DepartmentShortName">Short Name</label>
                                <input type="text" class="form-control" id="DepartmentShortName" name="DepartmentShortName" value="{data[3]}" required>
                            </div>

                            <div class="form-group">
                                <label for="DepartmentCode">Department Code</label>
                                <input type="text" class="form-control" id="DepartmentCode" name="DepartmentCode" value="{data[4]}" required>
                            </div>

                            <button type="submit" class="btn btn-primary">Update Department</button>
                        </form>
                    </div>
                </div>
            </div>
        </div>
    </div>
""")

import footer

print("""
</div>
<script src="../../assets/libs/jquery/dist/jquery.min.js"></script>
<script src="../../assets/libs/popper.js/dist/umd/popper.min.js"></script>
<script src="../../assets/libs/bootstrap/dist/js/bootstrap.min.js"></script>
<script src="../../dist/js/app.min.js"></script>
<script src="../../dist/js/app.init.js"></script>
<script src="../../dist/js/app-style-switcher.js"></script>
<script src="../../assets/libs/perfect-scrollbar/dist/perfect-scrollbar.jquery.min.js"></script>
<script src="../../assets/extra-libs/sparkline/sparkline.js"></script>
<script src="../../dist/js/waves.js"></script>
<script src="../../dist/js/sidebarmenu.js"></script>
<script src="../../dist/js/custom.min.js"></script>
</body>
</html>
""")
