#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import sys
import InstituteHeader

# Enable debugging
cgitb.enable(display=True)
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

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

# Fetch Department options
mycursor.execute("SELECT id, DepartmentName FROM departmentmaster")
departments = mycursor.fetchall()

# Fetch Year options
mycursor.execute("SELECT id, YearName FROM yearmaster")
years = mycursor.fetchall()

# Process form submission
form = cgi.FieldStorage()
if "btnSubmit" in form:
    Department = form.getvalue("Department")
    Year = form.getvalue("Year")
    HostelFees = form.getvalue("HostelFees") or 0
    TravelFees = form.getvalue("TravelFees") or 0
    CourseFees = form.getvalue("CourseFees") or 0
    DevelopmentFees = form.getvalue("DevelopmentFees") or 0

    # Calculate total
    TotalFees = float(HostelFees) + float(TravelFees) + float(CourseFees) + float(DevelopmentFees)

    # Insert query
    query = """
    INSERT INTO fessstructure (Department, Year, HostelFees, TravelFees, CourseFees, DevelopmentFees, TotalFees)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """
    val = (Department, Year, HostelFees, TravelFees, CourseFees, DevelopmentFees, TotalFees)
    mycursor.execute(query, val)
    mydb.commit()

    print("""
    <script>
    alert('✅ Fee Structure added successfully!');
    window.location.href='FeeStructureList.py';
    </script>
    """)

# Page UI
print("""
<!-- ============================================================== -->
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-12 d-flex no-block align-items-center">
                <h4 class="page-title">Add Fee Structure</h4>
            </div>
        </div>
    </div>
    <div class="container-fluid">
        <div class="card">
            <form class="form-horizontal" method="post" action="FeeStructureBackEnd.py">
                <div class="card-body">
                    <h4 class="card-title">Fee Structure Details</h4>
                    <div class="form-group row">
                        <label for="Department" class="col-sm-3 text-end control-label col-form-label">Department</label>
                        <div class="col-sm-9">
                            <select name="Department" class="form-control" required>
                                <option value="">-- Select Department --</option>
""")

# Populate departments dynamically
for dep in departments:
    print(f"<option value='{dep['DepartmentName']}'>{dep['DepartmentName']}</option>")

print("""
                            </select>
                        </div>
                    </div>

                    <div class="form-group row">
                        <label for="Year" class="col-sm-3 text-end control-label col-form-label">Year</label>
                        <div class="col-sm-9">
                            <select name="Year" class="form-control" required>
                                <option value="">-- Select Year --</option>
""")

# Populate years dynamically
for yr in years:
    print(f"<option value='{yr['YearName']}'>{yr['YearName']}</option>")

print("""
                            </select>
                        </div>
                    </div>

                    <div class="form-group row">
                        <label class="col-sm-3 text-end control-label col-form-label">Hostel Fees</label>
                        <div class="col-sm-9">
                            <input type="number" name="HostelFees" class="form-control" placeholder="Enter Hostel Fees" required>
                        </div>
                    </div>

                    <div class="form-group row">
                        <label class="col-sm-3 text-end control-label col-form-label">Travel Fees</label>
                        <div class="col-sm-9">
                            <input type="number" name="TravelFees" class="form-control" placeholder="Enter Travel Fees" required>
                        </div>
                    </div>

                    <div class="form-group row">
                        <label class="col-sm-3 text-end control-label col-form-label">Course Fees</label>
                        <div class="col-sm-9">
                            <input type="number" name="CourseFees" class="form-control" placeholder="Enter Course Fees" required>
                        </div>
                    </div>

                    <div class="form-group row">
                        <label class="col-sm-3 text-end control-label col-form-label">Development Fees</label>
                        <div class="col-sm-9">
                            <input type="number" name="DevelopmentFees" class="form-control" placeholder="Enter Development Fees" required>
                        </div>
                    </div>

                    <div class="form-group row">
                        <label class="col-sm-3 text-end control-label col-form-label">Total Fees</label>
                        <div class="col-sm-9">
                            <input type="number" name="TotalFees" id="TotalFees" class="form-control" placeholder="Total Fees" readonly>
                        </div>
                    </div>
                </div>

                <div class="border-top">
                    <div class="card-body">
                        <button type="submit" name="btnSubmit" class="btn btn-success">Submit</button>
                        <button type="reset" class="btn btn-secondary">Reset</button>
                    </div>
                </div>
            </form>
        </div>
    </div>
</div>

<!-- Auto Total Calculation -->
<script>
function calculateTotal() {
    var hostel = parseFloat(document.getElementsByName('HostelFees')[0].value) || 0;
    var travel = parseFloat(document.getElementsByName('TravelFees')[0].value) || 0;
    var course = parseFloat(document.getElementsByName('CourseFees')[0].value) || 0;
    var dev = parseFloat(document.getElementsByName('DevelopmentFees')[0].value) || 0;
    document.getElementById('TotalFees').value = hostel + travel + course + dev;
}
document.querySelectorAll('input[type=number]').forEach(el => el.addEventListener('input', calculateTotal));
</script>
""")

mycursor.close()
mydb.close()
