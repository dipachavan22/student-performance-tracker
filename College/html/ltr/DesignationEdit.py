#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import InstituteHeader

cgitb.enable()
print("Content-Type:text/html; charset=utf-8\n")

form = cgi.FieldStorage()
id = form.getvalue("id")

if not id:
    print("<h3>Error: Missing designation ID</h3>")
    exit()

# DB
mydb = mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor(dictionary=True)

# Fetch record
mycursor.execute("SELECT * FROM designationmaster WHERE id=%s", (id,))
designation = mycursor.fetchone()
if not designation:
    print("<h3>Error: Designation not found!</h3>")
    exit()

print(f"""
<div class="page-wrapper">
    <div class="container-fluid">
        <div class="row">
            <div class="col-12">
                <div class="card">
                    <div class="card-body">
                        <h4 class="card-title">Edit Designation</h4>
                        <form action="DesignationUpdate.py" method="post">
                            <input type="hidden" name="id" value="{id}">
                            <div class="form-group">
                                <label>Designation Name</label>
                                <input type="text" name="DesignationName" class="form-control" value="{designation['DesignationName']}" required>
                            </div>
                            <div class="form-group">
                                <label>Description</label>
                                <textarea name="DesignationDescription" class="form-control" rows="3" required>{designation['DesignationDescription']}</textarea>
                            </div>
                            <button type="submit" class="btn btn-primary">Update</button>
                            <a href="DesignationList.py" class="btn btn-secondary">Cancel</a>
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
