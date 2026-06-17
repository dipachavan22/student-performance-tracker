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
                        <h4 class="page-title">Year Master</h4>
                        <div class="d-flex align-items-center">
                            <nav aria-label="breadcrumb">
                                <ol class="breadcrumb">
                                    <li class="breadcrumb-item"><a href="index.py">Home</a></li>
                                    <li class="breadcrumb-item active" aria-current="page">Year Master</li>
                                </ol>
                            </nav>
                        </div>
                    </div>
                    <div class="col-7 align-self-center">
                        <div class="d-flex no-block justify-content-end align-items-center">
                            <div class="m-r-10">
                                <div class="lastmonth"></div>
                            </div>
                            <div class=""><small>YEAR ENTRY</small>
                                <h4 class="text-info m-b-0 font-medium">Add Year</h4>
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
                                <h4 class="card-title">Add Year</h4>
                                <h6 class="card-subtitle">Enter year details below</h6>

                                <form class="m-t-30" action="YearBackEnd.py" method="post">
                                    
                                    <div class="form-group">
                                        <label for="YearName">Year Name</label>
                                        <input type="text" class="form-control" id="YearName" name="YearName" placeholder="Enter year name" required>
                                    </div>

                                    <div class="form-group">
                                        <label for="Description">Description</label>
                                        <textarea class="form-control" id="Description" name="Description" placeholder="Enter description" rows="3" required></textarea>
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
