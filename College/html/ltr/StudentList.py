#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import sys
import os
import FacultyHeader

cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

# -----------------------------
# DB connection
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
# Get logged-in faculty’s division and year
# -----------------------------
faculty_name = FacultyHeader.faculty_data.get('FirstName', None)

if not faculty_name:
    print("<h3>Error: Faculty not found.</h3>")
    sys.exit()

mycursor.execute("""
    SELECT DivisionName, YearName 
    FROM facultiesallotment 
    WHERE FirstName = %s
""", (faculty_name,))
faculty_div_year = mycursor.fetchone()

if not faculty_div_year:
    print("<h3>Error: Faculty division/year not found.</h3>")
    sys.exit()

faculty_div_name = faculty_div_year['DivisionName']
faculty_year_name = faculty_div_year['YearName']

# -----------------------------
# Fetch students matching faculty's division and year
# -----------------------------
query = """
SELECT 
    s.id,
    CONCAT(s.FirstName, ' ', s.MiddleName, ' ', s.LastName) AS StudentFullName,
    s.Gender,
    s.DateOfBirth,
    s.SelectDepartmentName,
    s.SelectYear,
    d.DivisionName,
    s.RolINo,
    s.Street,
    s.City,
    s.`Pin Code`,
    s.ParentAadharNo,
    s.Email,
    s.Password,
    s.Photo,
    s.QRPhoto,
    s.created_at
FROM studentadd AS s
JOIN divisionmaster AS d 
    ON s.SelectDivision = d.id
WHERE d.DivisionName = %s AND s.SelectYear = %s
ORDER BY s.id DESC
"""
mycursor.execute(query, (faculty_div_name, faculty_year_name))
students = mycursor.fetchall()

# -----------------------------
# HTML Layout
# -----------------------------
print(f"""
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-6 align-self-center">
                <h4 class="page-title">Student List - Division: {faculty_div_name}, Year: {faculty_year_name}</h4>
                <nav aria-label="breadcrumb">
                    <ol class="breadcrumb">
                        <li class="breadcrumb-item"><a href="index.py">Home</a></li>
                        <li class="breadcrumb-item active">Student List</li>
                    </ol>
                </nav>
            </div>
            <div class="col-6 text-end">
                <a href="StudentAdd.py" class="btn btn-primary">+ Add Student</a>
            </div>
        </div>
    </div>

    <div class="container-fluid">
        <div class="card">
            <div class="card-body">
                <h4 class="card-title">All Students</h4>
                <div class="table-responsive">
                    <table class="table table-bordered table-striped" id="myTable">
                        <thead class="table-dark">
                            <tr>
                                <th>ID</th>
                                <th>Photo</th>
                                <th>QR Photo</th>
                                <th>Full Name</th>
                                <th>Gender</th>
                                <th>DOB</th>
                                <th>Department</th>
                                <th>Year</th>
                                <th>Division</th>
                                <th>Roll No</th>
                                <th>Parent Aadhar No</th>
                                <th>Email</th>
                                <th>Password</th>
                                <th>Street</th>
                                <th>City</th>
                                <th>Pin Code</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody>
""")

# -----------------------------
# Dynamic Rows
# -----------------------------
if students:
    for s in students:
        fullname = s['StudentFullName']
        student_id = s['id']

        # Default fallback
        photo_filename = s['Photo'] or "default.png"
        qr_filename = s['QRPhoto'] or "default_qr.png"

        # Correct file URLs based on student folder
        photo_url = f"upload/student/{student_id}/{photo_filename}"
        qr_url = f"upload/student/{student_id}/{qr_filename}"

        aadhar = s['ParentAadharNo'] or '-'
        password = s['Password'] or '-'

        print(f"""
            <tr>
                <td>{student_id}</td>
                <td><img src="{photo_url}" alt="Photo" width="60" height="60" 
                    style="border-radius:50%; object-fit:cover;"></td>
                <td><img src="{qr_url}" alt="QR Photo" width="60" height="60" 
                    style="border-radius:8px; object-fit:cover; border:1px solid #ccc;"></td>
                <td>{fullname}</td>
                <td>{s['Gender']}</td>
                <td>{s['DateOfBirth']}</td>
                <td>{s['SelectDepartmentName'] or '-'}</td>
                <td>{s['SelectYear'] or '-'}</td>
                <td>{s['DivisionName'] or '-'}</td>
                <td>{s['RolINo']}</td>
                <td>{aadhar}</td>
                <td>{s['Email']}</td>
                <td><input type="password" value="{password}" readonly 
                    style="border:none; background:transparent; width:100px;"></td>
                <td>{s['Street']}</td>
                <td>{s['City']}</td>
                <td>{s['Pin Code']}</td>
                <td style="text-align:center;">
                    <a href="StudentEdit.py?id={student_id}" class="btn btn-sm btn-warning mb-1">Edit</a><br>
                    <a href="index.py?id={student_id}" class="btn btn-sm btn-success mb-1">Generate QR</a><br>
                    <a href="StudentDelete.py?id={student_id}" class="btn btn-sm btn-danger"
                    onclick="return confirm('Are you sure you want to delete this student?');">Delete</a>
                </td>

            </tr>
        """)
else:
    print("""
        <tr>
            <td colspan="17" style="text-align:center;">No students found in this division and year.</td>
        </tr>
    """)

# -----------------------------
# End of Table and Page
# -----------------------------
print("""
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    </div>
</div>

<!-- DataTables and Export JS -->
<script src="https://cdn.datatables.net/1.11.3/js/jquery.dataTables.min.js"></script>
<script src="https://cdn.datatables.net/buttons/1.7.1/js/dataTables.buttons.min.js"></script>
<script src="https://cdn.datatables.net/buttons/1.7.1/js/buttons.flash.min.js"></script>
<script src="https://cdn.datatables.net/buttons/1.7.1/js/buttons.html5.min.js"></script>
<script src="https://cdn.datatables.net/buttons/1.7.1/js/buttons.print.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/jszip/3.1.3/jszip.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/pdfmake/0.1.32/pdfmake.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/pdfmake/0.1.32/vfs_fonts.js"></script>

<script>
  $(document).ready(function() {
    var table = $('#myTable').DataTable({
      dom: 'Bfrtip',
      buttons: [
        {
          extend: 'excelHtml5',
          title: 'Student List',
          filename: 'Student_List',
          text: 'Download Excel',
          orientation: 'landscape',
          pageSize: 'A4',
          exportOptions: {
            columns: ':visible'
          }
        },
        {
          extend: 'print',
          text: 'Print Report',
          orientation: 'landscape',
          pageSize: 'A4',
          customize: function (win) {
            $(win.document.body).css('font-size', '16pt');
            $(win.document.body).find('table').addClass('compact').css('font-size', 'inherit');
          },
          exportOptions: {
            columns: ':visible'
          }
        }
      ]
    });

    $('.buttons-print, .buttons-excel').addClass('btn btn-info');
  });
</script>
""")

# -----------------------------
# Cleanup
# -----------------------------
mycursor.close()
mydb.close()
