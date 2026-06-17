#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
cgitb.enable()

print("Content-Type:text/html\n")

form = cgi.FieldStorage()
year_id = form.getvalue("id")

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
mycursor.execute(f"SELECT * FROM yearmaster WHERE id={year_id}")
year = mycursor.fetchone()

# Import header
import InstituteHeader

# HTML form
print(f"""
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-5 align-self-center">
                <h4 class="page-title">Edit Year</h4>
                <div class="d-flex align-items-center">
                    <nav aria-label="breadcrumb">
                        <ol class="breadcrumb">
                            <li class="breadcrumb-item"><a href="index.py">Home</a></li>
                            <li class="breadcrumb-item active" aria-current="page">Edit Year</li>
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
                        <h4 class="card-title">Edit Year Details</h4>
                        <form action="YearUpdate.py" method="POST" class="m-t-30">
                            <div class="form-group">
                                <label for="id">ID</label>
                                <input type="number" class="form-control" id="id" name="id" value="{year[0]}" readonly>
                            </div>
                            <div class="form-group">
                                <label for="YearName">Year Name</label>
                                <input type="text" class="form-control" id="YearName" name="YearName" value="{year[1]}" required>
                            </div>
                            <div class="form-group">
                                <label for="Description">Description</label>
                                <input type="text" class="form-control" id="Description" name="Description" value="{year[2]}">
                            </div>
                            <button type="submit" class="btn btn-primary">Update</button>
                        </form>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
""")

# Import footer
import footer
