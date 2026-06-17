#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import sys
import FacultyHeader

# Enable CGI debugging
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

# -----------------------------
# Database Connection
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
# Fetch Attendance Records
# -----------------------------
query = """
SELECT 
    s.id,
    s.StudentName,
    s.Department,
    s.Year,
    s.Semester,
    s.Division,
    s.Subject,
    s.AttendanceDate,
    s.AbsentRollNo
FROM studentlectureattendance s
ORDER BY s.AttendanceDate DESC
"""
mycursor.execute(query)
attendances = mycursor.fetchall()

# -----------------------------
# HTML Layout
# -----------------------------
print("""
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-6 align-self-center">
                <h4 class="page-title">Student Lecture Attendance List</h4>
                <nav aria-label="breadcrumb">
                    <ol class="breadcrumb">
                        <li class="breadcrumb-item"><a href="index.py">Home</a></li>
                        <li class="breadcrumb-item active">Attendance List</li>
                    </ol>
                </nav>
            </div>
            <div class="col-6 text-end">
                <a href="studentlectureattendanceadd.py" class="btn btn-primary">+ Add Attendance</a>
            </div>
        </div>
    </div>

    <div class="container-fluid">
        <div class="card">
            <div class="card-body">
                <h4 class="card-title">All Attendance Records</h4>
                <div class="table-responsive">
                    <table class="table table-bordered table-striped" id="myTable">
                        <thead class="table-dark">
                            <tr>
                                <th>ID</th>
                                <th>Student Name</th>
                                <th>Department</th>
                                <th>Year</th>
                                <th>Semester</th>
                                <th>Division</th>
                                <th>Subject</th>
                                <th>Attendance Date</th>
                                <th>Absent Roll Numbers</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody>
""")

# -----------------------------
# Dynamic Rows
# -----------------------------
for a in attendances:
    print(f"""
        <tr>
            <td>{a['id']}</td>
            <td>{a['StudentName']}</td>
            <td>{a['Department']}</td>
            <td>{a['Year']}</td>
            <td>{a['Semester']}</td>
            <td>{a['Division']}</td>
            <td>{a['Subject']}</td>
            <td>{a['AttendanceDate']}</td>
            <td>{a['AbsentRollNo']}</td>
            <td>
                <a href="studentlectureattendanceedit.py?id={a['id']}" class="btn btn-sm btn-warning">Edit</a><br><br>
                <a href="studentlectureattendancedelete.py?id={a['id']}" class="btn btn-sm btn-danger"
                   onclick="return confirm('Are you sure you want to delete this attendance record?');">Delete</a>
            </td>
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
      <!-- DataTables Core JS -->
<script src="https://cdn.datatables.net/1.11.3/js/jquery.dataTables.min.js"></script>

<!-- Buttons Extension JS -->
<script src="https://cdn.datatables.net/buttons/1.7.1/js/dataTables.buttons.min.js"></script>
<script src="https://cdn.datatables.net/buttons/1.7.1/js/buttons.flash.min.js"></script>
<script src="https://cdn.datatables.net/buttons/1.7.1/js/buttons.html5.min.js"></script>
<script src="https://cdn.datatables.net/buttons/1.7.1/js/buttons.print.min.js"></script>

<!-- Export File Support -->
<script src="https://cdnjs.cloudflare.com/ajax/libs/jszip/3.1.3/jszip.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/pdfmake/0.1.32/pdfmake.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/pdfmake/0.1.32/vfs_fonts.js"></script>




<!--  Datatables-->                   
<script>
  $(document).ready(function() {
    // $('#myTable thead th').each(function () {
    //   var title = $(this).text();
    //   $(this).html('<label>' + title + '</label><br><input style="width:100px;" type="text" placeholder="Search Here" />');
    // });

    var table = $('#myTable').DataTable({
      dom: 'Bfrtip',
      buttons: [
        {
          extend: 'excelHtml5',
          title: 'Financial Year List',
          filename: 'Financial Year Details',
          text: 'Click Here to Download Excel Report',
          orientation: 'landscape',
          pageSize: 'A4',
          exportOptions: {
            columns: [1, 2, 3, 4, 5,6,7,8,9]
          }
        },
        {
          extend: 'print',
          text: 'Click here to Download / Print Report',
          orientation: 'landscape',
          pageSize: 'A4',
          customize: function (win) {
            $(win.document.body).css('font-size', '16pt');
            $(win.document.body).find('table').addClass('compact').css('font-size', 'inherit');
          },
          exportOptions: {
            columns: [1, 2, 3, 4, 5,6,7,8,9]
          }
        }
      ],
      initComplete: function () {
        this.api().columns().every(function () {
          var that = this;
          $('input', this.header()).on('keyup change clear', function () {
            if (that.search() !== this.value) {
              that.search(this.value).draw();
            }
          });
        });
      }
    });

    $('.buttons-print, .buttons-excel').addClass('btn waves-effect waves-light btn-infonew');
  });
</script>
 </body>

 </html>
""")

# -----------------------------
# Cleanup
# -----------------------------
mycursor.close()
mydb.close()

