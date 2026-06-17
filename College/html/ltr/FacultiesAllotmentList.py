#!C:/Python310/python.exe
import cgi
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")

import mysql.connector
import HODHeader

# Database Connection
mydb = mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor()

# Fetch all faculties allotment data
mycursor.execute("SELECT id, FirstName, MiddleName, LastName, YearName, DivisionName, ExamType, SubjectName, ClassTeacher FROM facultiesallotment")
faculties = mycursor.fetchall()

# HTML Page
print("""
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-5 align-self-center">
                <h4 class="page-title">Faculties Allotment List</h4>
                <nav aria-label="breadcrumb">
                    <ol class="breadcrumb">
                        <li class="breadcrumb-item"><a href="index.py">Home</a></li>
                        <li class="breadcrumb-item active" aria-current="page">Faculties Allotment List</li>
                    </ol>
                </nav>
            </div>
        </div>
    </div>
    <div class="container-fluid">
        <div class="row">
            <div class="col-12">
                <div class="card">
                    <div class="card-body">
                        <h4 class="card-title">All Faculties Allotment</h4>
                        <div class="table-responsive">
                            <table class="table table-bordered table-striped" id="myTable">
                                <thead class="table-dark">
                                    <tr>
                                        <th>ID</th>
                                        <th>First Name</th>
                                        <th>Middle Name</th>
                                        <th>Last Name</th>
                                        <th>Year</th>
                                        <th>Division</th>
                                        <th>Exam Type</th>
                                        <th>Subject</th>
                                        <th>Class Teacher</th>
                                        <th>Actions</th>
                                    </tr>
                                </thead>
                                <tbody>
""")

# Populate table rows
for fac in faculties:
    fid = fac[0]
    print(f"""
    <tr>
        <td>{fac[0]}</td>
        <td>{fac[1]}</td>
        <td>{fac[2] or ''}</td>
        <td>{fac[3]}</td>
        <td>{fac[4]}</td>
        <td>{fac[5]}</td>
        <td>{fac[6]}</td>
        <td>{fac[7]}</td>
        <td>{fac[8]}</td>
        <td>
            <a href='FacultiesAllotmentEdit.py?id={fid}' class='btn btn-sm btn-warning'>Edit</a>
            <a href='FacultiesAllotmentDelete.py?id={fid}' class='btn btn-sm btn-danger' onclick="return confirm('Are you sure you want to delete this record?');">Delete</a>
        </td>
    </tr>
    """)

print("""
                                </tbody>
                            </table>
                        </div>
                        <a href="FacultiesAllotment.py" class="btn btn-primary mt-3">Add New Faculty Allotment</a>
                    </div>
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


