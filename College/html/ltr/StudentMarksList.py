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
# Fetch all student marks with joined data
# -----------------------------
query = """
SELECT 
    sm.id,
    sm.StudentName,
    sm.Department,
    sm.Year,
    sm.Semester,
    sm.Division,
    sm.RollNo,
    sm.Subject,
    sm.ObtainMarks,
    sm.TotalMarks,
    sm.Status,
    sm.CreatedAt
FROM studentmarks sm
ORDER BY sm.id DESC
"""
mycursor.execute(query)
marks = mycursor.fetchall()

# -----------------------------
# HTML Layout
# -----------------------------
print("""
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-6 align-self-center">
                <h4 class="page-title">Student Marks List</h4>
                <nav aria-label="breadcrumb">
                    <ol class="breadcrumb">
                        <li class="breadcrumb-item"><a href="index.py">Home</a></li>
                        <li class="breadcrumb-item active">Student Marks</li>
                    </ol>
                </nav>
            </div>
            <div class="col-6 text-end">
                <a href="StudentMarks.py" class="btn btn-primary">+ Add Marks</a>
            </div>
        </div>
    </div>

    <div class="container-fluid">
        <div class="card">
            <div class="card-body">
                <h4 class="card-title">All Uploaded Marks</h4>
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
                                <th>Roll No</th>
                                <th>Subject</th>
                                <th>Obtain Marks</th>
                                <th>Total Marks</th>       <!-- ✅ Added -->
                                <th>Status</th>            <!-- ✅ Added -->
                                <th>Created Date</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody>
""")

# -----------------------------
# Dynamic Rows
# -----------------------------
if marks:
    for m in marks:
        print(f"""
        <tr>
            <td>{m['id']}</td>
            <td>{m['StudentName']}</td>
            <td>{m['Department']}</td>
            <td>{m['Year']}</td>
            <td>{m['Semester']}</td>
            <td>{m['Division']}</td>
            <td>{m['RollNo']}</td>
            <td>{m['Subject']}</td>
            <td>{m['ObtainMarks']}</td>
            <td>{m['TotalMarks']}</td>   <!-- ✅ Added -->
            <td>{m['Status']}</td>        <!-- ✅ Added -->
            <td>{m['CreatedAt']}</td>
            <td>
                <a href="StudentMarksEdit.py?id={m['id']}" class="btn btn-sm btn-warning">Edit</a><br><br>
                <a href="StudentMarksDelete.py?id={m['id']}" class="btn btn-sm btn-danger" 
                   onclick="return confirm('Are you sure you want to delete this record?');">Delete</a>
            </td>
        </tr>
        """)
else:
    print("""
        <tr>
            <td colspan="13" class="text-center text-muted">No marks uploaded yet.</td>
        </tr>
    """)

# -----------------------------
# End Table and Page
# -----------------------------
print("""
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    </div>
</div>
""")

# -----------------------------
# DataTables JS
# -----------------------------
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

<script>
  $(document).ready(function() {
    var table = $('#myTable').DataTable({
      dom: 'Bfrtip',
      buttons: [
        {
          extend: 'excelHtml5',
          title: 'Student Marks List',
          filename: 'Student Marks Report',
          text: 'Download Excel Report',
          orientation: 'landscape',
          pageSize: 'A4',
          exportOptions: { columns: ':visible' }
        },
        {
          extend: 'print',
          text: 'Print / Download Report',
          orientation: 'landscape',
          pageSize: 'A4',
          customize: function (win) {
            $(win.document.body).css('font-size', '14pt');
            $(win.document.body).find('table')
              .addClass('compact')
              .css('font-size', 'inherit');
          },
          exportOptions: { columns: ':visible' }
        }
      ]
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
import footer   # ✅ Footer import at the end
