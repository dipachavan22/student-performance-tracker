#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import FacultyHeader
from datetime import date
import os, http.cookies

cgitb.enable()
print("Content-Type:text/html\n")

try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="college",
        ssl_disabled=True,
        use_pure=True
    )
    cursor = db.cursor(dictionary=True)

    cookie = http.cookies.SimpleCookie()
    cookie.load(os.environ.get("HTTP_COOKIE", ""))
    faculty_id = cookie.get("faculty_id")
    faculty_id_value = faculty_id.value if faculty_id else None

    role_text = "Faculty"
    

    # ✅ FIX: define today's date for attendance
    today_str = date.today().strftime("%Y-%m-%d")

    if faculty_id_value:
        cursor.execute("""
            SELECT f.FirstName, f.LastName, d.DepartmentName
            FROM addfaculties f
            JOIN departmentmaster d ON f.Department = d.id
            WHERE f.id = %s
        """, (faculty_id_value,))
        faculty = cursor.fetchone()


        if faculty:
            fname, lname = faculty["FirstName"], faculty["LastName"]
            department = faculty["DepartmentName"]

            # ---------- Class Teacher Check ----------
            cursor.execute("""
                SELECT DivisionName, ClassTeacher 
                FROM facultiesallotment 
                WHERE FirstName=%s AND LastName=%s
            """, (fname, lname))
            allotment = cursor.fetchone()

            if allotment and allotment["ClassTeacher"].lower() == "yes":
                role_text = "Class Teacher"
                division_name = allotment["DivisionName"]

                # ✅ FIX: correct field names
                cursor.execute("""
                    SELECT COUNT(*) AS total 
                    FROM studentadd 
                    WHERE SelectDivision=%s AND SelectDepartmentName=%s
                """, (division_name, department))
                total_students = cursor.fetchone()["total"]
            else:
                division_name = None

            # ---------- Assignments Uploaded ----------
            cursor.execute("""
                SELECT COUNT(*) AS total
                FROM assignmentmaster 
                WHERE DepartmentName=%s 
                AND Subject IN (
                    SELECT SubjectName FROM facultiesallotment 
                    WHERE FirstName=%s AND LastName=%s
                )
            """, (department, fname, lname))
            assignments_uploaded = cursor.fetchone()["total"]

            # ---------- Exam Papers Uploaded ----------
            cursor.execute("""
                SELECT COUNT(*) AS total
                FROM examquestionpaper
                WHERE DepartmentName=%s 
                AND Subject IN (
                    SELECT SubjectName FROM facultiesallotment 
                    WHERE FirstName=%s AND LastName=%s
                )
            """, (department, fname, lname))
            exam_papers_uploaded = cursor.fetchone()["total"]

            # ---------- Average Marks ----------
            cursor.execute("""
                SELECT AVG(ObtainMarks) AS avg_marks
                FROM studentmarks
                WHERE Department=%s
                AND Subject IN (
                    SELECT SubjectName FROM facultiesallotment 
                    WHERE FirstName=%s AND LastName=%s
                )
            """, (department, fname, lname))
            avg_marks_data = cursor.fetchone()
            avg_marks = round(avg_marks_data["avg_marks"], 2) if avg_marks_data["avg_marks"] else 0

            # ---------- Attendance ----------
            cursor.execute("""
                SELECT COUNT(*) AS total 
                FROM studentadd 
                WHERE SelectDepartmentName=%s
            """, (department,))
            total_students = cursor.fetchone()["total"]

            cursor.execute("""
                SELECT AbsentRollNo FROM studentlectureattendance 
                WHERE Department=%s AND AttendanceDate=%s
            """, (department, today_str))
            absent_rows = cursor.fetchall()

            absent_count = 0
            for row in absent_rows:
                if row["AbsentRollNo"]:
                    absent_count += len(row["AbsentRollNo"].split(','))

            attendance_today = total_students - absent_count

except Exception as e:
    print(f"<h3 style='color:red'>Database Error: {e}</h3>")
finally:
    try:
        cursor.close()
        db.close()
    except:
        pass

# ------------------ HTML OUTPUT ------------------
print(f"""
<!DOCTYPE html>
<html dir="ltr" lang="en">
<head>
    <meta charset="utf-8">
    <title>Faculty Dashboard</title>
    <link href="../../dist/css/style.min.css" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        body {{
            background-color: #f8f9fa;
        }}
        .card {{
            border-radius: 15px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }}
        .card-body h2 {{
            font-size: 2.2rem;
            font-weight: bold;
        }}
        canvas {{
            max-width: 100%;
        }}
    </style>
</head>
</head>
<body>
<div id="main-wrapper">
    <div class="page-wrapper">
        <div class="container-fluid">
            <div class="row">
                <div class="col-md-12">
                    <div class="card bg-secondary text-white">
                        <div class="card-body">
                            <h4>Welcome, {fname} {lname} ({role_text})</h4>
                            <p><b>Department:</b> {department}</p>
                        </div>
                    </div>
                </div>
            </div>

            <div class="row">
""")

if role_text == "Class Teacher":
    print(f"""
                <div class="col-md-3">
                    <div class="card bg-info text-white">
                        <div class="card-body">
                            <h6>Total Students in My Division</h6>
                            <h2>{total_students}</h2>
                        </div>
                    </div>
                </div>
    """)

print(f"""
                <div class="col-md-3">
                    <div class="card bg-primary text-white">
                        <div class="card-body">
                            <h6>Assignments Uploaded</h6>
                            <h2>{assignments_uploaded}</h2>
                        </div>
                    </div>
                </div>

                <div class="col-md-3">
                    <div class="card bg-warning text-white">
                        <div class="card-body">
                            <h6>Exam Papers Uploaded</h6>
                            <h2>{exam_papers_uploaded}</h2>
                        </div>
                    </div>
                </div>

                <div class="col-md-3">
                    <div class="card bg-success text-white">
                        <div class="card-body">
                            <h6>Average Marks of My Students</h6>
                            <h2>{avg_marks}</h2>
                        </div>
                    </div>
                </div>

                <div class="col-md-3">
                    <div class="card bg-danger text-white">
                        <div class="card-body">
                            <h6>Today's Attendance Records</h6>
                            <h2>{attendance_today}</h2>
                        </div>
                    </div>
                </div>
            </div>
<!-- Chart Section -->
            <div class="row mt-4">
                <div class="col-md-6">
                    <div class="card">
                        <div class="card-body">
                            <h5 class="card-title text-center">Student Performance (Bar Chart)</h5>
                            <canvas id="marksChart" height="200"></canvas>
                        </div>
                    </div>
                </div>

                <div class="col-md-6">
                    <div class="card">
                        <div class="card-body">
                            <h5 class="card-title text-center">Attendance Overview (Pie Chart)</h5>
                            <canvas id="attendanceChart" height="200"></canvas>
                        </div>
                    </div>
                </div>
            </div>

        </div>
    </div>
</div>

<!-- Chart.js Script -->
<script>
    // ---------------- BAR CHART ----------------
    const ctxMarks = document.getElementById('marksChart').getContext('2d');
    new Chart(ctxMarks, {{
        type: 'bar',
        data: {{
            labels: ['Assignments', 'Exam Papers', 'Average Marks'],
            datasets: [{{
                label: 'Performance Summary',
                data: [{assignments_uploaded}, {exam_papers_uploaded}, {avg_marks}],
                backgroundColor: ['#007bff', '#ffc107', '#28a745'],
                borderRadius: 8
            }}]
        }},
        options: {{
            responsive: true,
            plugins: {{
                legend: {{
                    display: false
                }},
                tooltip: {{
                    enabled: true,
                    backgroundColor: '#333',
                    titleColor: '#fff',
                    bodyColor: '#fff'
                }}
            }},
            scales: {{
                y: {{
                    beginAtZero: true,
                    ticks: {{
                        stepSize: 1
                    }}
                }}
            }},
            animation: {{
                duration: 1200,
                easing: 'easeOutBounce'
            }}
        }}
    }});

    // ---------------- PIE CHART ----------------
    const ctxAttendance = document.getElementById('attendanceChart').getContext('2d');
    new Chart(ctxAttendance, {{
        type: 'pie',
        data: {{
            labels: ['Present', 'Absent'],
            datasets: [{{
                data: [{attendance_today}, {absent_count}],
                backgroundColor: ['#28a745', '#dc3545'],
                hoverOffset: 15
            }}]
        }},
        options: {{
            responsive: true,
            plugins: {{
                legend: {{
                    position: 'bottom',
                    labels: {{
                        font: {{
                            size: 14
                        }}
                    }}
                }},
                tooltip: {{
                    callbacks: {{
                        label: function(context) {{
                            let label = context.label || '';
                            let value = context.parsed;
                            let total = context.dataset.data.reduce((a,b)=>a+b,0);
                            let percentage = ((value / total) * 100).toFixed(1);
                            return label + ': ' + value + ' (' + percentage + '%)';
                        }}
                    }}
                }}
            }},
            animation: {{
                animateScale: true,
                animateRotate: true
            }}
        }}
    }});
</script>
""")
import footer
print("</body></html>")
