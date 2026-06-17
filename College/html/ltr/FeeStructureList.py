#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import InstituteHeader

cgitb.enable()
print("Content-Type:text/html; charset=utf-8\n")

# DB
mydb = mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor(dictionary=True)

# Fetch fee structures with department & year names
mycursor.execute("""
SELECT f.id, f.Department, f.Year, f.HostelFees, f.TravelFees, f.CourseFees, f.DevelopmentFees, f.TotalFees,
       d.DepartmentName AS DeptName, y.YearName AS YearName
FROM fessstructure f
LEFT JOIN (
    SELECT DepartmentName, MIN(id) AS min_id
    FROM departmentmaster
    GROUP BY DepartmentName
) d ON f.Department = d.DepartmentName
LEFT JOIN (
    SELECT YearName, MIN(id) AS min_id
    FROM yearmaster
    GROUP BY YearName
) y ON f.Year = y.YearName
ORDER BY f.id DESC
""")
fees = mycursor.fetchall()

print("""
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-12 d-flex justify-content-between align-items-center">
                <h4 class="page-title">Fee Structure List</h4>
                <a href="FeeStructure.py" class="btn btn-primary">+ Add Fee Structure</a>
            </div>
        </div>
    </div>
    <div class="container-fluid">
        <div class="card">
            <div class="card-body">
                <div class="table-responsive">
                    <table class="table table-bordered table-striped" id="myTable">
                        <thead class="thead-dark">
                            <tr>
                                <th>ID</th>
                                <th>Department</th>
                                <th>Year</th>
                                <th>Hostel Fees</th>
                                <th>Travel Fees</th>
                                <th>Course Fees</th>
                                <th>Development Fees</th>
                                <th>Total Fees</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody>
""")

if fees:
    for f in fees:
        print(f"""
            <tr>
                <td>{f['id']}</td>
                <td>{f['Department']}</td>
                <td>{f['Year']}</td>
                <td>{f['HostelFees']}</td>
                <td>{f['TravelFees']}</td>
                <td>{f['CourseFees']}</td>
                <td>{f['DevelopmentFees']}</td>
                <td>{f['TotalFees']}</td>
                <td>
                    <a href="FeeStructureEdit.py?id={f['id']}" class="btn btn-sm btn-warning">Edit</a>
                    <a href="FeeStructureDelete.py?id={f['id']}" class="btn btn-sm btn-danger" onclick="return confirm('Are you sure?');">Delete</a>
                </td>
            </tr>
        """)
else:
    print('<tr><td colspan="9" class="text-center text-danger">No Fee Structures Found!</td></tr>')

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
