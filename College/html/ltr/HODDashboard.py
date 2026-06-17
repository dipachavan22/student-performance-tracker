#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import HODHeader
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

    # Counts
    cursor.execute("SELECT COUNT(*) AS total_divisions FROM divisionmaster")
    total_divisions = cursor.fetchone()['total_divisions']

    cursor.execute("SELECT COUNT(*) AS total_semesters FROM semestermaster")
    total_semesters = cursor.fetchone()['total_semesters']

    cursor.execute("SELECT COUNT(*) AS total_subjects FROM addsubject")
    total_subjects = cursor.fetchone()['total_subjects']

    cursor.execute("SELECT COUNT(DISTINCT FirstName, LastName) AS total_faculties FROM facultiesallotment")
    total_faculties = cursor.fetchone()['total_faculties']

    # Semester-wise subject data
    cursor.execute("SELECT SemesterName, COUNT(*) AS subject_count FROM subjectmaster GROUP BY SemesterName")
    semesterwise_data = cursor.fetchall()

    # Division-wise faculty count
    cursor.execute("SELECT DivisionName, COUNT(*) AS faculty_count FROM facultiesallotment GROUP BY DivisionName")
    divisionwise_data = cursor.fetchall()

except Exception as e:
    total_divisions = total_semesters = total_subjects = total_faculties = 0
    semesterwise_data = []
    divisionwise_data = []
    db_error = str(e)
else:
    db_error = None
finally:
    try:
        cursor.close()
        db.close()
    except:
        pass

# ------------------ Prepare JS Data ------------------
semester_js = ",\n".join([f"{{ semester: '{row['SemesterName']}', subjects: {row['subject_count']} }}" for row in semesterwise_data])
division_js = ",\n".join([f"{{ division: '{row['DivisionName']}', faculties: {row['faculty_count']} }}" for row in divisionwise_data])

# ------------------ HTML OUTPUT ------------------
print(f"""
<!DOCTYPE html>
<html dir="ltr" lang="en">
<head>
     <meta charset="utf-8">
     <meta http-equiv="X-UA-Compatible" content="IE=edge">
     <meta name="viewport" content="width=device-width, initial-scale=1">
     <title>HOD Dashboard</title>
     <link href="../../dist/css/style.min.css" rel="stylesheet">
     <script src="https://code.jquery.com/jquery-3.6.0.min.js"></script>
     <script src="https://cdnjs.cloudflare.com/ajax/libs/raphael/2.3.0/raphael.min.js"></script>
     <script src="https://cdnjs.cloudflare.com/ajax/libs/morris.js/0.5.1/morris.min.js"></script>
     <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/morris.js/0.5.1/morris.css">
</head>
<body>
<div id="main-wrapper">



    <div class="page-wrapper">
        <div class="container-fluid">

            {"<h3 style='color:red'>Database Error: " + db_error + "</h3>" if db_error else ""}

            <!-- Info Cards -->
            <div class="row">
                <div class="col-md-3">
                    <div class="card bg-info text-white"><div class="card-body"><h6>Total Divisions</h6><h2>{total_divisions}</h2></div></div>
                </div>
                <div class="col-md-3">
                    <div class="card bg-success text-white"><div class="card-body"><h6>Total Semesters</h6><h2>{total_semesters}</h2></div></div>
                </div>
                <div class="col-md-3">
                    <div class="card bg-warning text-white"><div class="card-body"><h6>Total Subjects Offered</h6><h2>{total_subjects}</h2></div></div>
                </div>
                <div class="col-md-3">
                    <div class="card bg-danger text-white"><div class="card-body"><h6>Total Faculties</h6><h2>{total_faculties}</h2></div></div>
                </div>
            </div>

            <!-- Charts -->
            <div class="row">
                <div class="col-md-6">
                    <div id="semester-chart" style="height: 300px;"></div>
                </div>
                <div class="col-md-6">
                    <div id="division-chart" style="height: 300px;"></div>
                </div>
            </div>
        </div>
    </div>
</div>

<script>
$(function() {{
    new Morris.Bar({{
        element: 'semester-chart',
        data: [{semester_js}],
        xkey: 'semester',
        ykeys: ['subjects'],
        labels: ['Subjects'],
        barColors: ['#26c6da']
    }});

    new Morris.Bar({{
        element: 'division-chart',
        data: [{division_js}],
        xkey: 'division',
        ykeys: ['faculties'],
        labels: ['Faculties'],
        barColors: ['#1e88e5']
    }});
}});
</script>

</body>
</html>
""")
import footer
