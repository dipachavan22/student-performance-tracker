#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import InstituteHeader

cgitb.enable()
print("Content-Type:text/html; charset=utf-8\n")

form = cgi.FieldStorage()
faculty_id = form.getvalue("id")
if not faculty_id:
    print("<h3>Error: Faculty ID missing!</h3>")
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
mycursor = mydb.cursor(dictionary=True, buffered=True)

# Fetch faculty
mycursor.execute("SELECT * FROM addfaculties WHERE id=%s", (faculty_id,))
faculty = mycursor.fetchone()
if not faculty:
    print("<h3>Error: Faculty not found!</h3>")
    exit()

# Fetch Designations & Departments dynamically
mycursor.execute("SELECT id, DesignationName FROM designationmaster ORDER BY DesignationName ASC")
designations = mycursor.fetchall()
mycursor.execute("SELECT id, DepartmentName FROM departmentmaster ORDER BY DepartmentName ASC")
departments = mycursor.fetchall()

print(f"""
<div class="page-wrapper">
    <div class="container-fluid">
        <div class="row">
            <div class="col-12">
                <div class="card">
                    <div class="card-body">
                        <h4 class="card-title">Edit Faculty</h4>
                        <form action="FacultyUpdate.py" enctype="multipart/form-data" method="post">
                            <input type="hidden" name="id" value="{faculty_id}">
                            <div class="form-group">
                                <label>First Name</label>
                                <input type="text" name="FirstName" class="form-control" value="{faculty['FirstName']}" required>
                            </div>
                            <div class="form-group">
                                <label>Middle Name</label>
                                <input type="text" name="MiddleName" class="form-control" value="{faculty['MiddleName'] or ''}">
                            </div>
                            <div class="form-group">
                                <label>Last Name</label>
                                <input type="text" name="LastName" class="form-control" value="{faculty['LastName']}" required>
                            </div>
                            <div class="form-group">
                                <label>Gender</label>
                                <select name="Gender" class="form-control" required>
                                    <option value="">Select Gender</option>
                                    <option value="Male" {"selected" if faculty['Gender']=="Male" else ""}>Male</option>
                                    <option value="Female" {"selected" if faculty['Gender']=="Female" else ""}>Female</option>
                                    <option value="Other" {"selected" if faculty['Gender']=="Other" else ""}>Other</option>
                                </select>
                            </div>
                            <div class="form-group">
                                <label>Date of Birth</label>
                                <input type="date" name="DateOfBirth" class="form-control" value="{faculty['DateOfBirth']}" required>
                            </div>
                            <div class="form-group">
                                <label>Age</label>
                                <input type="number" name="Age" class="form-control" value="{faculty['Age']}" required>
                            </div>
                            <div class="form-group">
                                <label>Email</label>
                                <input type="email" name="Email" class="form-control" value="{faculty['Email']}" required>
                            </div>
                            <div class="form-group">
                                <label>Phone No</label>
                                <input type="text" name="PhoneNo" class="form-control" value="{faculty['PhoneNo']}" maxlength="10" required>
                            </div>
                            <div class="form-group">
                                <label>Password</label>
                                <input type="text" name="Password" class="form-control" value="{faculty['Password']}" required>
                            </div>
                            <div class="form-group">
                                <label>Designation</label>
                                <select name="Designation" class="form-control" required>
                                    <option value="">Select Designation</option>
""")
for d in designations:
    selected = "selected" if faculty["Designation"]==d["id"] else ""
    print(f'<option value="{d["id"]}" {selected}>{d["DesignationName"]}</option>')

print("""
                                </select>
                            </div>
                            <div class="form-group">
                                <label>Department</label>
                                <select name="Department" class="form-control" required>
                                    <option value="">Select Department</option>
""")
for dept in departments:
    selected = "selected" if faculty["Department"]==dept["id"] else ""
    print(f'<option value="{dept["id"]}" {selected}>{dept["DepartmentName"]}</option>')

photo_path = f"upload/faculty/{faculty_id}/{faculty['Photo']}" if faculty['Photo'] else ""
print(f"""
                                </select>
                            </div>
                            <div class="form-group">
                                <label>Street</label>
                                <input type="text" name="Street" class="form-control" value="{faculty['Street']}" required>
                            </div>
                            <div class="form-group">
                                <label>City</label>
                                <input type="text" name="City" class="form-control" value="{faculty['City']}" required>
                            </div>
                            <div class="form-group">
                                <label>Pincode</label>
                                <input type="text" name="Pincode" class="form-control" value="{faculty['Pincode']}" required>
                            </div>
                            <div class="form-group">
                                <label>Photo</label>
                                <input type="file" name="Photo" class="form-control">
                                {f'<br><img src="{photo_path}" width="80">' if photo_path else ''}
                            </div>
                            <button type="submit" class="btn btn-primary">Update Faculty</button>
                            <a href="FacultyList.py" class="btn btn-secondary">Cancel</a>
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
