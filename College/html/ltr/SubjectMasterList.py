#!C:/Python310/python.exe
import cgi      # html support
import cgitb
cgitb.enable()
# print("Content-Type:text/html\n")
import HODHeader
# Database connection
import mysql.connector
mydb=mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled="True",
    use_pure="True"
)
cur = mydb.cursor()

# Fetch all subjects
cur.execute("SELECT id, DepartmentName, YearName, SemesterName, ExamType, DivisionName, SubjectName FROM subjectmaster")
subjects = cur.fetchall()

# HTML Page Layout
print("""
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-5 align-self-center">
                <h4 class="page-title">Subject Master List</h4>
                <div class="d-flex align-items-center">
                    <nav aria-label="breadcrumb">
                        <ol class="breadcrumb">
                            <li class="breadcrumb-item"><a href="index.py">Home</a></li>
                            <li class="breadcrumb-item active" aria-current="page">Subject Master</li>
                        </ol>
                    </nav>
                </div>
            </div>
            <div class="col-7 align-self-center">
                <div class="d-flex no-block justify-content-end align-items-center">
                    <a href="SubjectMasterForm.py" class="btn btn-primary">+ Add New Subject</a>
                </div>
            </div>
        </div>
    </div>

    <div class="container-fluid">
        <div class="row">
            <div class="col-12">
                <div class="card">
                    <div class="card-body">
                        <h4 class="card-title">Subject Master Records</h4>
                        <div class="table-responsive">
                            <table class="table table-bordered table-striped" id="myTable">
                                <thead class="thead-dark">
                                    <tr>
                                        <th>ID</th>
                                        <th>Department Name</th>
                                        <th>Year</th>
                                        <th>Semester</th>
                                        <th>Exam Type</th>
                                        <th>Division</th>
                                        <th>Subject Name</th>
                                        <th>Action</th>
                                    </tr>
                                </thead>
                                <tbody>
""")

if len(subjects) == 0:
    print("<tr><td colspan='8' class='text-center text-danger'>No Records Found</td></tr>")
else:
    for row in subjects:
        id = row[0]
        DepartmentName = row[1]
        YearName = row[2]
        SemesterName = row[3]
        ExamType = row[4]
        DivisionName = row[5]
        SubjectName = row[6]

        print(f"""
            <tr>
                <td>{id}</td>
                <td>{DepartmentName}</td>
                <td>{YearName}</td>
                <td>{SemesterName}</td>
                <td>{ExamType}</td>
                <td>{DivisionName}</td>
                <td>{SubjectName}</td>
                <td>
                    <a href='SubjectMasterEdit.py?id={id}' class='btn btn-sm btn-warning'>Edit</a>
                    <a href='SubjectMasterDelete.py?id={id}' class='btn btn-sm btn-danger' onclick="return confirm('Are you sure you want to delete this subject?');">Delete</a>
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
            columns: [1, 2, 3, 4, 5,6,7]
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
            columns: [1, 2, 3, 4, 5,6,7]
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


