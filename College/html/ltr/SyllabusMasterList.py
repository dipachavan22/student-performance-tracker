#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
cgitb.enable()
import FacultyHeader

print("Content-Type:text/html\n")

# ----------------------------
# Database connection
# ----------------------------
mydb = mysql.connector.connect(
    host="localhost",
    port="3306",
    user="",
    password="",
    database="college",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor()
mycursor.execute("SELECT * FROM syllabusmaster ORDER BY id ")
syllabus_list = mycursor.fetchall()

# ----------------------------
# Generate table rows
# ----------------------------
tr_html = ""
for s in syllabus_list:
    syllabus_id, DepartmentName, YearName, SemesterName, DivisionName, SubjectName, SyllabusImage = s
    file_path = f"/College/html/ltr/upload/syllabus/{syllabus_id}/{SyllabusImage}"
    
    tr_html += f"""
<tr>
    <td>
        <a href="SyllabusMasterDelete.py?id={syllabus_id}"class="btn btn-sm btn-danger" onclick="return confirm('Are you sure?');">Delete</a>
        <a href="SyllabusMasterEdit.py?id={syllabus_id}"class="btn btn-sm btn-warning">Edit</a>
    </td>
    <td>{syllabus_id}</td>
    <td>{DepartmentName}</td>
    <td>{YearName}</td>
    <td>{SemesterName}</td>
    <td>{DivisionName}</td>
    <td>{SubjectName}</td>
    <td><a href="{file_path}" target="_blank">View File</a></td>
</tr>
"""

# ----------------------------
# HTML Page
# ----------------------------
print(f"""
<div class="page-wrapper">
    <div class="container-fluid">
        <h2>Syllabus Master List</h2>
        <div class="card">
            <div class="card-body">
                <div class="table-responsive">
                    <table class="table" id="myTable">
                        <thead class="table-dark">
                            <tr>
                                <th>Action</th>
                                <th>ID</th>
                                <th>Department</th>
                                <th>Year</th>
                                <th>Semester</th>
                                <th>Division</th>
                                <th>Subject</th>
                                <th>File</th>
                            </tr>
                        </thead>
                        <tbody>
                            {tr_html}
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    </div>
</div>
""")
print("""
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
            columns: [0,1, 2, 3,4,5,6,7]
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
            columns: [0,1, 2, 3,4,5,6,7]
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
