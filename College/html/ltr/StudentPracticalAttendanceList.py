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

# DB connection
mydb = mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor(dictionary=True)

# Fetch all records
mycursor.execute("SELECT * FROM studentpracticalattendance ORDER BY id DESC")
records = mycursor.fetchall()

# HTML Page
print("""
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-6 align-self-center">
                <h4 class="page-title">Practical Attendance List</h4>
            </div>
            <div class="col-6 text-end">
                <a href="StudentPracticalAttendanceAdd.py" class="btn btn-primary">+ Add Attendance</a>
            </div>
        </div>
    </div>
    <div class="container-fluid">
        <div class="card">
            <div class="card-body">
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
                                <th>Absent Roll No</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody>
""")

for r in records:
    print(f"""
        <tr>
            <td>{r['id']}</td>
            <td>{r['StudentName']}</td>
            <td>{r['Department']}</td>
            <td>{r['Year']}</td>
            <td>{r['Semester']}</td>
            <td>{r['Division']}</td>
            <td>{r['Subject']}</td>
            <td>{r['AttendanceDate']}</td>
            <td>{r['AbsentRollNo'] or '-'}</td>
            <td>
                <a href="StudentPracticalAttendanceEdit.py?id={r['id']}" class="btn btn-sm btn-warning">Edit</a><br><br>
                <a href="StudentPracticalAttendanceDelete.py?id={r['id']}" class="btn btn-sm btn-danger"
                   onclick="return confirm('Are you sure you want to delete this record?');">Delete</a>
            </td>
        </tr>
    """)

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

mycursor.close()
mydb.close()

