#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import InstituteHeader

cgitb.enable()
print("Content-Type:text/html; charset=utf-8\n")

form = cgi.FieldStorage()
fee_id = form.getvalue("id")
if not fee_id:
    print("<h3>Error: Fee ID missing!</h3>")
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

# Fetch fee structure
mycursor.execute("SELECT * FROM fessstructure WHERE id=%s", (fee_id,))
fee = mycursor.fetchone()
if not fee:
    print("<h3>Error: Fee Structure not found!</h3>")
    exit()

# Fetch dynamic departments and years
mycursor.execute("SELECT DepartmentName FROM departmentmaster ORDER BY DepartmentName")
departments = mycursor.fetchall()
mycursor.execute("SELECT YearName FROM yearmaster ORDER BY YearName")
years = mycursor.fetchall()

print(f"""
<div class="page-wrapper">
    <div class="container-fluid">
        <div class="card">
            <form method="post" action="FeeStructureUpdate.py">
                <input type="hidden" name="id" value="{fee_id}">
                <div class="card-body">
                    <h4 class="card-title">Edit Fee Structure</h4>

                    <div class="form-group">
                        <label>Department</label>
                        <select name="Department" class="form-control" required>
                            <option value="">-- Select Department --</option>
""")
for dep in departments:
    selected = "selected" if fee['Department']==dep['DepartmentName'] else ""
    print(f"<option value='{dep['DepartmentName']}' {selected}>{dep['DepartmentName']}</option>")

print("""
                        </select>
                    </div>

                    <div class="form-group">
                        <label>Year</label>
                        <select name="Year" class="form-control" required>
                            <option value="">-- Select Year --</option>
""")
for yr in years:
    selected = "selected" if fee['Year']==yr['YearName'] else ""
    print(f"<option value='{yr['YearName']}' {selected}>{yr['YearName']}</option>")

print(f"""
                        </select>
                    </div>

                    <div class="form-group">
                        <label>Hostel Fees</label>
                        <input type="number" name="HostelFees" class="form-control" value="{fee['HostelFees']}" required>
                    </div>

                    <div class="form-group">
                        <label>Travel Fees</label>
                        <input type="number" name="TravelFees" class="form-control" value="{fee['TravelFees']}" required>
                    </div>

                    <div class="form-group">
                        <label>Course Fees</label>
                        <input type="number" name="CourseFees" class="form-control" value="{fee['CourseFees']}" required>
                    </div>

                    <div class="form-group">
                        <label>Development Fees</label>
                        <input type="number" name="DevelopmentFees" class="form-control" value="{fee['DevelopmentFees']}" required>
                    </div>

                    <div class="form-group">
                        <label>Total Fees</label>
                        <input type="number" name="TotalFees" id="TotalFees" class="form-control" value="{fee['TotalFees']}" readonly>
                    </div>
                </div>

                <div class="card-footer">
                    <button type="submit" class="btn btn-primary">Update</button>
                    <a href="FeeStructureList.py" class="btn btn-secondary">Cancel</a>
                </div>
            </form>
        </div>
    </div>
</div>

<script>
function calculateTotal() {{
    var hostel = parseFloat(document.getElementsByName('HostelFees')[0].value) || 0;
    var travel = parseFloat(document.getElementsByName('TravelFees')[0].value) || 0;
    var course = parseFloat(document.getElementsByName('CourseFees')[0].value) || 0;
    var dev = parseFloat(document.getElementsByName('DevelopmentFees')[0].value) || 0;
    document.getElementById('TotalFees').value = hostel + travel + course + dev;
}}
document.querySelectorAll('input[type=number]').forEach(el => el.addEventListener('input', calculateTotal));
</script>
""")
import footer
mycursor.close()
mydb.close()
