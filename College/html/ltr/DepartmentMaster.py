#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
cgitb.enable()
import InstituteHeader  
print("""
       <!-- Page wrapper  -->
        <div class="page-wrapper">
            <!-- ============================================================== -->
            <!-- Bread crumb and right sidebar toggle -->
            <!-- ============================================================== -->
            <div class="page-breadcrumb">
                <div class="row">
                    <div class="col-5 align-self-center">
                        <h4 class="page-title">Department Master</h4>
                        <div class="d-flex align-items-center">
                            <nav aria-label="breadcrumb">
                                <ol class="breadcrumb">
                                    <li class="breadcrumb-item"><a href="index.py">Home</a></li>
                                    <li class="breadcrumb-item active" aria-current="page">Department Master</li>
                                </ol>
                            </nav>
                        </div>
                    </div>
                    <div class="col-7 align-self-center">
                        <div class="d-flex no-block justify-content-end align-items-center">
                            <div class="m-r-10">
                                <div class="lastmonth"></div>
                            </div>
                            <div class=""><small>DEPARTMENT ENTRY</small>
                                <h4 class="text-info m-b-0 font-medium">Add Department</h4>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            <!-- ============================================================== -->
            <!-- End Bread crumb -->
            <!-- ============================================================== -->
            <div class="container-fluid">
                <!-- ============================================================== -->
                <!-- Start Page Content -->
                <!-- ============================================================== -->
                <div class="row">
                    <div class="col-12">
                        <div class="card">
                            <div class="card-body">
                                <h4 class="card-title">Add Department</h4>
                                <h6 class="card-subtitle">Enter department details below</h6>

                                <form class="m-t-30" action="DepartmentBackEnd.py" enctype="multipart/form-data" method="post">
                                    
                                    <div class="form-group">
                                        <label for="DepartmentName">Department Name</label>
                                        <input type="text" class="form-control" id="DepartmentName" name="DepartmentName" required>
                                    </div>

                                    <div class="form-group">
                                        <label for="DepartmentShortName">Department Short Name</label>
                                        <input type="text" class="form-control" id="DepartmentShortName" name="DepartmentShortName" required>
                                    </div>

                                    <div class="form-group">
                                        <label for="DepartmentLogoImage">Department Logo</label>
                                        <input type="file" class="form-control" id="DepartmentLogoImage" name="DepartmentLogoImage" required>
                                    </div>

                                    <div class="form-group">
                                        <label for="DepartmentCode">Department Code</label>
                                        <input type="text" class="form-control" id="DepartmentCode" name="DepartmentCode" required>
                                    </div>

                                    <button type="submit" class="btn btn-primary">Submit</button>
                                </form>
                            </div>
                        </div>
                    </div>
                </div>
                <!-- ============================================================== -->
                <!-- End Page Content -->
                <!-- ============================================================== -->
            </div>
""")
import footer 
