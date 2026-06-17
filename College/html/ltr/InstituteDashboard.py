#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import InstituteHeader

cgitb.enable()

print("Content-Type: text/html\n")

# ------------------ Connect to DB ------------------
try:
    db = mysql.connector.connect(
        host="localhost",
        user="",
        password="",
        database="college",
        ssl_disabled=True,
        use_pure=True
    )
    cursor = db.cursor(dictionary=True)

    # ----------- Info Cards -----------
    cursor.execute("SELECT COUNT(*) AS total_departments FROM departmentmaster")
    total_departments = cursor.fetchone()['total_departments']

    cursor.execute("SELECT COUNT(*) AS total_faculties FROM addfaculties")
    total_faculties = cursor.fetchone()['total_faculties']

    cursor.execute("SELECT COUNT(*) AS total_students FROM studentadd")
    total_students = cursor.fetchone()['total_students']

    cursor.execute("SELECT COUNT(DISTINCT Designation) AS total_designations FROM addfaculties")
    total_designations = cursor.fetchone()['total_designations']

    # ----------- Academic Years Active -----------
    cursor.execute("SELECT DISTINCT SelectYear FROM studentadd ORDER BY SelectYear DESC")
    academic_years = cursor.fetchall()

    # ----------- Student Distribution by Department -----------
    cursor.execute("""
        SELECT SelectDepartmentName AS Department, COUNT(*) AS count
        FROM studentadd
        GROUP BY SelectDepartmentName
    """)
    department_distribution = cursor.fetchall()

    # ----------- Faculty Count by Designation -----------
    cursor.execute("""
        SELECT Designation, COUNT(*) AS count
        FROM addfaculties
        GROUP BY Designation
    """)
    faculty_by_designation = cursor.fetchall()

    # ----------- Year-wise Student Count -----------
    cursor.execute("""
        SELECT SelectYear AS year, COUNT(*) AS students
        FROM studentadd
        GROUP BY SelectYear
    """)
    yearwise_data = cursor.fetchall()

    # ----------- Fee Structure Comparison -----------
    # Change 'Total' below to your correct column name if different
    cursor.execute("""
        SELECT Department, SUM(TotalFees) AS fee
        FROM fessstructure
        GROUP BY Department
    """)
    fee_data = cursor.fetchall()

except Exception as e:
    total_departments = total_faculties = total_students = total_designations = 0
    yearwise_data = []
    fee_data = []
    academic_years = []
    department_distribution = []
    faculty_by_designation = []
    db_error = str(e)
else:
    db_error = None
finally:
    try:
        cursor.close()
        db.close()
    except:
        pass

# ------------------ Prepare JS data ------------------
dept_js = ",\n".join([f"{{ department: '{row['Department']}', students: {row['count']} }}" for row in department_distribution])
faculty_js = ",\n".join([f"{{ designation: '{row['Designation']}', count: {row['count']} }}" for row in faculty_by_designation])
yearwise_js = ",\n".join([f"{{ year: '{row['year']}', students: {row['students']} }}" for row in yearwise_data])
fee_js = ",\n".join([f"{{ department: '{row['Department']}', fee: {row['fee']} }}" for row in fee_data])

# ------------------ Output HTML ------------------
print(f"""
<!DOCTYPE html>
<html dir="ltr" lang="en">
<head>
    <meta charset="utf-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Institute Dashboard</title>

    <link href="../../dist/css/style.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdn.datatables.net/1.11.3/css/jquery.dataTables.min.css">
    <link rel="stylesheet" href="https://cdn.datatables.net/buttons/1.7.1/css/buttons.dataTables.min.css">
</head>
<body>
<div id="main-wrapper">

    <div class="page-wrapper">
        <div class="container-fluid">

            {"<h3 style='color:red'>Database Error: " + db_error + "</h3>" if db_error else ""}

            <!-- Info Cards -->
            <div class="row">
                <div class="col-md-3">
                    <div class="card bg-cyan text-white"><div class="card-body"><h6>Total Departments</h6><h2>{total_departments}</h2></div></div>
                </div>
                <div class="col-md-3">
                    <div class="card bg-orange text-white"><div class="card-body"><h6>Total Faculties</h6><h2>{total_faculties}</h2></div></div>
                </div>
                <div class="col-md-3">
                    <div class="card bg-purple text-white"><div class="card-body"><h6>Total Students</h6><h2>{total_students}</h2></div></div>
                </div>
                <div class="col-md-3">
                    <div class="card bg-success text-white"><div class="card-body"><h6>Total Designations</h6><h2>{total_designations}</h2></div></div>
                </div>
            </div>

            <!-- Academic Years -->
            <div class="card mt-3">
                <div class="card-body">
                    <h5 class="card-title">Academic Years Active</h5>
                    <ul>
                        {''.join(f"<li>{row['SelectYear']}</li>" for row in academic_years)}
                    </ul>
                </div>
            </div>

            <!-- Charts -->
            <div class="row">
                <div class="col-md-6"><div id="dept-distribution" style="height: 300px;"></div></div> <br><br>
                <div class="col-md-6"><div id="faculty-designation" style="height: 300px;"></div></div>
            </div>
            <br>
            <br>
            <div class="row mt-3">
                <div class="col-md-6"><div id="yearwise-student" style="height: 300px;"></div></div>
                
                <div class="col-md-6"><div id="fee-comparison" style="height: 300px;"></div></div>
            </div>
            <br>
            <br>

        </div>
    </div>
</div>

<!-- JS Libraries -->
<script src="https://code.jquery.com/jquery-3.6.0.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/raphael/2.3.0/raphael.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/morris.js/0.5.1/morris.min.js"></script>

<script>
// ---------------------
// Morris.js Charts
// ---------------------
$(function() {{
    new Morris.Bar({{
        element: 'dept-distribution',
        data: [{dept_js}],
        xkey: 'department',
        ykeys: ['students'],
        labels: ['Students'],
        barColors: ['#ff9800'],
        resize: true
    }});

    new Morris.Bar({{
        element: 'faculty-designation',
        data: [{faculty_js}],
        xkey: 'designation',
        ykeys: ['count'],
        labels: ['Faculties'],
        barColors: ['#4caf50'],
        resize: true
    }});

    new Morris.Bar({{
        element: 'yearwise-student',
        data: [{yearwise_js}],
        xkey: 'year',
        ykeys: ['students'],
        labels: ['Students'],
        barColors: ['#1e88e5'],
        resize: true
    }});

    new Morris.Bar({{
        element: 'fee-comparison',
        data: [{fee_js}],
        xkey: 'department',
        ykeys: ['fee'],
        labels: ['Total Fees'],
        barColors: ['#26c6da'],
        resize: true
    }});
}});
</script>

</body>
</html>
""")
import footer
