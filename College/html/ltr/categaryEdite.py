#!C:/Python310/python.exe
import cgi      # html support
import cgitb
cgitb.enable()
# print("Content-Type:text/html\n")
import header
form=cgi.FieldStorage()
cid=form.getvalue("cid")
import mysql.connector
mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="college",
    ssl_disabled="True",
    use_pure="True"
)
mycursor=mydb.cursor()
query=f""" select * from categary WHERE id={cid}"""
print(query)
mycursor.execute(query)
myresult=mycursor.fetchone()
print(f""" 
  <!-- Page wrapper  -->
        <!-- ============================================================== -->
        <div class="page-wrapper">
            <!-- ============================================================== -->
            <!-- Bread crumb and right sidebar toggle -->
            <!-- ============================================================== -->
            <div class="page-breadcrumb">
                <div class="row">
                    <div class="col-5 align-self-center">
                        <h4 class="page-title">Form Basic</h4>
                        <div class="d-flex align-items-center">
                            <nav aria-label="breadcrumb">
                                <ol class="breadcrumb">
                                    <li class="breadcrumb-item"><a href="#">Home</a></li>
                                    <li class="breadcrumb-item active" aria-current="page">Library</li>
                                </ol>
                            </nav>
                        </div>
                    </div>
                    <div class="col-7 align-self-center">
                        <div class="d-flex no-block justify-content-end align-items-center">
                            <div class="m-r-10">
                                <div class="lastmonth"></div>
                            </div>
                            <div class=""><small>LAST MONTH</small>
                                <h4 class="text-info m-b-0 font-medium">$58,256</h4></div>
                        </div>
                    </div>
                </div>
            </div>
            <!-- ============================================================== -->
            <!-- End Bread crumb and right sidebar toggle -->
            <!-- ============================================================== -->
            <!-- ============================================================== -->
            <!-- Container fluid  -->
            <!-- ============================================================== -->
            <div class="container-fluid">
                <!-- ============================================================== -->
                <!-- Start Page Content -->
                <!-- ============================================================== -->
                <!-- row -->
                <div class="row">
                    <div class="col-12">
                        <div class="card">
                            <div class="card-body">
                                <h4 class="card-title">Shop Form</h4>
                                <h6 class="card-subtitle"> All with bootstrap element classies </h6>
                                <form class= "m-t-30" action="categaryUpdate.py" enctype="multipart/form-data" method="post">
                                    <div class="form-group">
                                        <label for="exampleInputEmail1">Sr.No</label>
                                        <input type="text" class="form-control" id="id" name="id" value="{myresult[0]}" readonly>
                                    </div>
                                    
                                    <div class="form-group">
                                        <label for="exampleInputPassword1">Name</label>
                                        <input type="text" class="form-control" id="Name"  name="Name" value="{myresult[2]}">
                                    </div>
                                     
                                    <div class="form-group">
                                        <label for="exampleInputPassword1">Type</label>
                                        <input type="text" class="form-control" id="Type"  name="Type" value="{myresult[3]}">
                                    </div>
                                    <div class="form-group">
                                        <label for="exampleInputPassword1">Description</label>
                                        <input type="text" class="form-control" id="Description"  name="Description" value="{myresult[4]}">
                                    </div>
                                   
                                    <button type="submit" class="btn btn-primary">Submit</button>
                                </form>
                            </div>
                        </div>
                    </div>
                </div>
                <!-- row -->
                
                <!-- ============================================================== -->
                <!-- End PAge Content -->
                <!-- ============================================================== -->
                <!-- ============================================================== -->
                <!-- Right sidebar -->
                <!-- ============================================================== -->
                <!-- .right-sidebar -->
                <!-- ============================================================== -->
                <!-- End Right sidebar -->
                <!-- ============================================================== -->
            </div>
            <!-- ============================================================== -->
            <!-- End Container fluid  -->
            <!-- ============================================================== -->
            <!-- ============================================================== -->
""")
import footer