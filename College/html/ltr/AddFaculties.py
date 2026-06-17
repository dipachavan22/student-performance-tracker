#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import InstituteHeader

cgitb.enable()
print("Content-Type:text/html; charset=utf-8\n")

# -----------------------------
# Database connection
# -----------------------------
mydb = mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled="True",
    use_pure="True"
)
mycursor = mydb.cursor(dictionary=True)

# Fetch Designations dynamically
mycursor.execute("SELECT id, DesignationName FROM designationmaster ORDER BY DesignationName ASC")
designations = mycursor.fetchall()

# Fetch Departments dynamically
mycursor.execute("SELECT id, DepartmentName FROM departmentmaster ORDER BY DepartmentName ASC")
departments = mycursor.fetchall()

# -----------------------------
# HTML Form
# -----------------------------
print("""
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-5 align-self-center">
                <h4 class="page-title">Add Faculty</h4>
                <nav aria-label="breadcrumb">
                    <ol class="breadcrumb">
                        <li class="breadcrumb-item"><a href="index.py">Home</a></li>
                        <li class="breadcrumb-item active">Add Faculty</li>
                    </ol>
                </nav>
            </div>
        </div>
    </div>

    <div class="container-fluid">
        <div class="row">
            <div class="col-12">
                <div class="card">
                    <div class="card-body">
                        <h4 class="card-title">Faculty Details</h4>
                        <form class="m-t-30" action="AddFacultiesBackEnd.py" enctype="multipart/form-data" method="post">

                            <div class="form-group">
                                <label>First Name</label>
                                <input type="text" class="form-control" name="FirstName" required>
                            </div>

                            <div class="form-group">
                                <label>Middle Name</label>
                                <input type="text" class="form-control" name="MiddleName">
                            </div>

                            <div class="form-group">
                                <label>Last Name</label>
                                <input type="text" class="form-control" name="LastName" required>
                            </div>

                            <div class="form-group">
                                <label>Gender</label>
                                <select class="form-control" name="Gender" required>
                                    <option value="">Select Gender</option>
                                    <option value="Male">Male</option>
                                    <option value="Female">Female</option>
                                    <option value="Other">Other</option>
                                </select>
                            </div>

                            <div class="form-group">
                                <label>Date of Birth</label>
                                <input type="date" class="form-control" name="DateOfBirth" required>
                            </div>

                            <div class="form-group">
                                <label>Age</label>
                                <input type="number" class="form-control" name="Age" required>
                            </div>

                            <div class="form-group">
                                <label>Email</label>
                                <input type="email" class="form-control" name="Email" required>
                            </div>

                            <div class="form-group">
                                <label>Phone Number</label>
                                <input type="tel" class="form-control" name="PhoneNo" maxlength="10" required>
                            </div>

                            <div class="form-group">
                                <label>Password</label>
                                <input type="password" class="form-control" name="Password" required>
                            </div>

                            <div class="form-group">
                                <label>Designation</label>
                                <select class="form-control" name="Designation" required>
                                    <option value="">Select Designation</option>
""")

# Dynamic Designation options
for d in designations:
    print(f'<option value="{d["id"]}">{d["DesignationName"]}</option>')

print("""
                                </select>
                            </div>

                            <div class="form-group">
                                <label>Department</label>
                                <select class="form-control" name="Department" required>
                                    <option value="">Select Department</option>
""")

# Dynamic Department options
for dept in departments:
    print(f'<option value="{dept["id"]}">{dept["DepartmentName"]}</option>')

print("""
                                </select>
                            </div>

                            <div class="form-group">
                                <label>Street</label>
                                <input type="text" class="form-control" name="Street" required>
                            </div>

                            <div class="form-group">
                                <label>City</label>
                                <input type="text" class="form-control" name="City" required>
                            </div>

                            <div class="form-group">
                                <label>Pincode</label>
                                <input type="text" class="form-control" name="Pincode" required>
                            </div>

                            <div class="form-group">
                                <label>Photo</label>
                                <input type="file" class="form-control" name="Photo" required>
                            </div>

                            <button type="submit" class="btn btn-primary">Add Faculty</button>
                        </form>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
""")
import footer
mycursor.close()
mydb.close()
