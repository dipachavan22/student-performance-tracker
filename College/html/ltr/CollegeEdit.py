#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import os
import InstituteHeader

cgitb.enable()
print("Content-Type:text/html; charset=utf-8\n")

form = cgi.FieldStorage()
id = form.getvalue("id")

if not id:
    print("<h3>Error: Missing college ID.</h3>")
    exit()

# DB Connection
mydb = mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor(dictionary=True)

# Get record
mycursor.execute("SELECT * FROM collegemaster WHERE id=%s", (id,))
college = mycursor.fetchone()

if not college:
    print("<h3>College not found.</h3>")
    exit()

# Image path
logo_path = f"upload/college/{id}/{college['CollegeLogoImage']}"
if not os.path.exists(f"C:/xampp/htdocs/College/html/ltr/{logo_path}"):
    logo_path = "assets/images/noimage.png"

# ------------------ HTML Form ------------------
print(f"""
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-5 align-self-center">
                <h4 class="page-title">Edit College</h4>
                <nav aria-label="breadcrumb">
                    <ol class="breadcrumb">
                        <li class="breadcrumb-item"><a href="index.py">Home</a></li>
                        <li class="breadcrumb-item"><a href="CollegeList.py">College List</a></li>
                        <li class="breadcrumb-item active">Edit</li>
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
                        <form class="m-t-30" action="CollegeUpdate.py" enctype="multipart/form-data" method="post">
                            <input type="hidden" name="id" value="{id}">

                            <div class="form-group">
                                <label>Current Logo</label><br>
                                <img src="{logo_path}" width="100" height="100" style="border-radius:8px;">
                            </div>

                            <div class="form-group">
                                <label for="CollegeLogoImage">Change Logo (optional)</label>
                                <input type="file" class="form-control" name="CollegeLogoImage">
                            </div>

                            <div class="form-group">
                                <label>College Name</label>
                                <input type="text" class="form-control" name="CollegeName" value="{college['CollegeName']}" required>
                            </div>

                            <div class="form-group">
                                <label>Email ID</label>
                                <input type="email" class="form-control" name="EmailId" value="{college['EmailId']}" required>
                            </div>

                            <div class="form-group">
                                <label>Institute Code</label>
                                <input type="text" class="form-control" name="InstituteCode" value="{college['InstituteCode']}" required>
                            </div>

                            <div class="form-group">
                                <label>Phone Number</label>
                                <input type="tel" class="form-control" name="PhoneNo" value="{college['PhoneNo']}" maxlength="10" required>
                            </div>

                            <div class="form-group">
                                <label>Establish Year</label>
                                <input type="number" class="form-control" name="EstablishYear" value="{college['EstablishYear']}" required>
                            </div>

                            <div class="form-group">
                                <label>Address</label>
                                <textarea class="form-control" name="Address" rows="3" required>{college['Address']}</textarea>
                            </div>

                            <button type="submit" class="btn btn-primary">Update</button>
                            <a href="CollegeList.py" class="btn btn-secondary">Cancel</a>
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
