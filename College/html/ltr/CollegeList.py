#!C:/Python310/python.exe
# -*- coding: utf-8 -*-

import cgi
import cgitb
import mysql.connector
import os
import InstituteHeader

# Enable debugging
cgitb.enable(display=True)
print("Content-Type:text/html\n")

# ----------------------------
# Database Connection
# ----------------------------
mydb = mysql.connector.connect(
    host="localhost",
    port="3306",
    user="",
    password="",
    database="college",   # <-- change to your DB name
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor(dictionary=True)

# ----------------------------
# Fetch Data from collegemaster
# ----------------------------
mycursor.execute("SELECT * FROM collegemaster ORDER BY id ")
records = mycursor.fetchall()

# ----------------------------
# HTML Output
# ----------------------------
print("""
<!-- Page wrapper  -->
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-5 align-self-center">
                <h4 class="page-title">College List</h4>
                <div class="d-flex align-items-center">
                    <nav aria-label="breadcrumb">
                        <ol class="breadcrumb">
                            <li class="breadcrumb-item"><a href="index.py">Home</a></li>
                            <li class="breadcrumb-item active" aria-current="page">College List</li>
                        </ol>
                    </nav>
                </div>
            </div>
            <div class="col-7 align-self-center">
                <div class="d-flex no-block justify-content-end align-items-center">
                    <a href="CollegeMaster.py" class="btn btn-primary">+ Add College</a>
                </div>
            </div>
        </div>
    </div>

    <div class="container-fluid">
        <!-- Table -->
        <div class="row">
            <div class="col-12">
                <div class="card">
                    <div class="card-body">
                        <h4 class="card-title">All Colleges</h4>
                        <div class="table-responsive">
                            <table class="table table-bordered table-striped" id="myTable">
                                <thead class="thead-dark">
                                    <tr>
                                        <th>ID</th>
                                        <th>Logo</th>
                                        <th>College Name</th>
                                        <th>Email ID</th>
                                        <th>Institute Code</th>
                                        <th>Phone No</th>
                                        <th>Establish Year</th>
                                        <th>Address</th>
                                        <th>Actions</th>
                                    </tr>
                                </thead>
                                <tbody>
""")

if records:
    for row in records:
        id = row["id"]
        CollegeLogoImage = row["CollegeLogoImage"]
        CollegeName = row["CollegeName"]
        EmailId = row["EmailId"]
        InstituteCode = row["InstituteCode"]
        PhoneNo = row["PhoneNo"]
        EstablishYear = row["EstablishYear"]
        Address = row["Address"]

        # Construct logo path
        logo_path = f"upload/college/{id}/{CollegeLogoImage}"
        if not os.path.exists(f"C:/xampp/htdocs/College/html/ltr/{logo_path}"):
            logo_path = "assets/images/noimage.png"  # fallback if missing

        print(f"""
            <tr>
                <td>{id}</td>
                <td><img src="{logo_path}" width="60" height="60" style="border-radius:8px;"></td>
                <td>{CollegeName}</td>
                <td>{EmailId}</td>
                <td>{InstituteCode}</td>
                <td>{PhoneNo}</td>
                <td>{EstablishYear}</td>
                <td>{Address}</td>
                <td>
                    <a href="CollegeEdit.py?id={id}" class="btn btn-sm btn-warning">Edit</a>
                    <a href="CollegeDelete.py?id={id}" class="btn btn-sm btn-danger" 
                       onclick="return confirm('Are you sure you want to delete this college?');">Delete</a>
                </td>
            </tr>
        """)
else:
    print("""
        <tr><td colspan='9' class='text-center text-danger'>No colleges found!</td></tr>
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
            columns: [0,1, 2, 3, 4, 5,6,7,8]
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
            columns: [0,1, 2, 3, 4, 5,6,7,8]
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

# Close DB
mycursor.close()
mydb.close()
