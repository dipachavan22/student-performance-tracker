#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import FacultyHeader

cgitb.enable()
print("Content-Type:text/html; charset=utf-8\n")


# -----------------------------
# Connect to DB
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
# Fetch dropdown data
# -----------------------------
mycursor.execute("""
    SELECT CONCAT(FirstName,' ',MiddleName,' ',LastName) AS FullName,
           RolINo AS RollNo
    FROM studentadd
    ORDER BY FirstName ASC
""")
students = mycursor.fetchall()


mycursor.execute("SELECT DepartmentName FROM departmentmaster ORDER BY DepartmentName ASC")
departments = mycursor.fetchall()

mycursor.execute("SELECT YearName FROM yearmaster ORDER BY YearName ASC")
years = mycursor.fetchall()

mycursor.execute("SELECT SemesterName FROM semestermaster ORDER BY SemesterName ASC")
semesters = mycursor.fetchall()

mycursor.execute("SELECT DivisionName FROM divisionmaster ORDER BY DivisionName ASC")
divisions = mycursor.fetchall()

mycursor.execute("SELECT SubjectName FROM addsubject ORDER BY SubjectName ASC")
subjects = mycursor.fetchall()

# -----------------------------
# HTML Form
# -----------------------------
print("""
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-6 align-self-center">
                <h4 class="page-title">Add Student Lecture Attendance</h4>
                <nav aria-label="breadcrumb">
                    <ol class="breadcrumb">
                        <li class="breadcrumb-item"><a href="index.py">Home</a></li>
                        <li class="breadcrumb-item active">Add Attendance</li>
                    </ol>
                </nav>
            </div>
        </div>
    </div>

    <div class="container-fluid">
        <div class="card">
            <div class="card-body">
                <form action="StudentLectureAttendanceBackEnd.py" method="post" class="m-t-30">

                    <!-- Student Name -->
                    <div class="form-group">
                        <label>Student Name</label>
                        <select class="form-control" name="StudentName" id="studentSelect" required>
                            <option value="">Select Student</option>
""")

for s in students:
    print(f'<option value="{s["FullName"]}" data-roll="{s["RollNo"]}">{s["FullName"]} (Roll: {s["RollNo"]})</option>')

print("""
                        </select>
                    </div>
                    
                    <!-- Department -->
                    <div class="form-group">
                        <label>Department</label>
                        <select class="form-control" name="Department" required>
                            <option value="">Select Department</option>
""")

for d in departments:
    print(f'<option value="{d["DepartmentName"]}">{d["DepartmentName"]}</option>')

print("""
                        </select>
                    </div>

                    <!-- Year -->
                    <div class="form-group">
                        <label>Year</label>
                        <select class="form-control" name="Year" required>
                            <option value="">Select Year</option>
""")

for y in years:
    print(f'<option value="{y["YearName"]}">{y["YearName"]}</option>')

print("""
                        </select>
                    </div>

                    <!-- Semester -->
                    <div class="form-group">
                        <label>Semester</label>
                        <select class="form-control" name="Semester" required>
                            <option value="">Select Semester</option>
""")

for sem in semesters:
    print(f'<option value="{sem["SemesterName"]}">{sem["SemesterName"]}</option>')

print("""
                        </select>
                    </div>

                    <!-- Division -->
                    <div class="form-group">
                        <label>Division</label>
                        <select class="form-control" name="Division" required>
                            <option value="">Select Division</option>
""")

for div in divisions:
    print(f'<option value="{div["DivisionName"]}">{div["DivisionName"]}</option>')

print("""
                        </select>
                    </div>

                    <!-- Subject -->
                    <div class="form-group">
                        <label>Subject</label>
                        <select class="form-control" name="Subject" required>
                            <option value="">Select Subject</option>
""")

for sub in subjects:
    print(f'<option value="{sub["SubjectName"]}">{sub["SubjectName"]}</option>')

print("""
                        </select>
                    </div>

                    <!-- Attendance Date -->
                    <div class="form-group">
                        <label>Attendance Date</label>
                        <input type="date" class="form-control" name="AttendanceDate" required>
                    </div>

                    <!-- Absent Roll Numbers -->
                    <div class="form-group">
                        <label>Absent Students Roll No (comma-separated)</label>
                        <input type="text" class="form-control" name="AbsentRollNo" placeholder="e.g. 23,25,30">
                    </div>

                    <button type="submit" class="btn btn-success">Save Attendance</button>
                    <a href="StudentLectureAttendanceList.py" class="btn btn-secondary">Cancel</a>
                </form>
            </div>
        </div>
    </div>
</div>

<script>
// Auto-fill roll number if needed (optional)
document.getElementById('studentSelect').addEventListener('change', function() {
    // You can use this to pre-fill absent roll numbers or other logic
});
</script>
""")

mycursor.close()
mydb.close()
import footer
