#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import FacultyHeader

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
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor(dictionary=True)

# -----------------------------
# Fetch Dropdown Data
# -----------------------------
mycursor.execute("SELECT id, DepartmentName FROM departmentmaster ORDER BY DepartmentName ASC")
departments = mycursor.fetchall()

mycursor.execute("SELECT id, YearName FROM yearmaster ORDER BY YearName ASC")
years = mycursor.fetchall()

mycursor.execute("SELECT id, DivisionName FROM divisionmaster ORDER BY DivisionName ASC")
divisions = mycursor.fetchall()

# -----------------------------
# HTML Form
# -----------------------------
print("""
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-5 align-self-center">
                <h4 class="page-title">Add Student</h4>
                <nav aria-label="breadcrumb">
                    <ol class="breadcrumb">
                        <li class="breadcrumb-item"><a href="index.py">Home</a></li>
                        <li class="breadcrumb-item active">Add Student</li>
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
                        <h4 class="card-title">Student Details</h4>
                        <form class="m-t-30" action="StudentAddBackEnd.py" method="post" enctype="multipart/form-data">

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
                                <label>Select Department Name</label>
                                <select class="form-control" name="SelectDepartmentName" required>
                                    <option value="">Select Department</option>
""")

# Dynamic Department dropdown
for dept in departments:
    print(f'<option value="{dept["DepartmentName"]}">{dept["DepartmentName"]}</option>')

print("""
                                </select>
                            </div>

                            <div class="form-group">
                                <label>Select Year</label>
                                <select class="form-control" name="SelectYear" required>
                                    <option value="">Select Year</option>
""")

for y in years:
    print(f'<option value="{y["YearName"]}">{y["YearName"]}</option>')

print("""
                                </select>
                            </div>

                            <div class="form-group">
                                <label>Select Division</label>
                                <select class="form-control" name="SelectDivision" required>
                                    <option value="">Select Division</option>
""")

for div in divisions:
    print(f'<option value="{div["id"]}">{div["DivisionName"]}</option>')

print("""
                                </select>
                            </div>

                            <div class="form-group">
                                <label>Roll No</label>
                                <input type="text" class="form-control" name="RollNo" required>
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
                                <label>Pin Code</label>
                                <input type="text" class="form-control" name="PinCode" maxlength="6" required>
                            </div>
                            <div class="form-group">
                                <label>Email</label>
                                <input type="email" class="form-control" name="Email" placeholder="Enter student email" required>
                            </div>
      
                            <div class="form-group">
                                <label>Parent Aadhar No</label>
                                <input type="text" class="form-control" name="ParentAadharNo" maxlength="12" pattern="\\d{12}" title="Enter 12-digit Aadhar Number" required>
                            </div>

                            <div class="form-group">
                                <label>Password</label>
                                <input type="password" class="form-control" name="Password" minlength="6" required>
                            </div>

                            <div class="form-group">
                                <label>Upload Photo</label>
                                <input type="file" class="form-control" name="Photo" accept="image/*" required>
                            </div>
                            <div class="form-group">
                                <label>QR Photo</label>
                                <input type="file" class="form-control" name="QRPhoto" accept="image/*" >
                            </div>
      

                            <button type="submit" class="btn btn-primary">Add Student</button>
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
