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
                <h4 class="page-title">College Master</h4>
                <div class="d-flex align-items-center">
                    <nav aria-label="breadcrumb">
                        <ol class="breadcrumb">
                            <li class="breadcrumb-item"><a href="index.py">Home</a></li>
                            <li class="breadcrumb-item active" aria-current="page">College Master</li>
                        </ol>
                    </nav>
                </div>
            </div>
            <div class="col-7 align-self-center">
                <div class="d-flex no-block justify-content-end align-items-center">
                    <div class="m-r-10">
                        <div class="lastmonth"></div>
                    </div>
                    <div class="">
                        <small>COLLEGE ENTRY</small>
                        <h4 class="text-info m-b-0 font-medium">Add College</h4>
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
                        <h4 class="card-title">Add College</h4>
                        <h6 class="card-subtitle">Enter college details below</h6>

                        <form class="m-t-30" action="CollegeBackEnd.py" enctype="multipart/form-data" method="post">

                            <div class="form-group">
                                <label for="CollegeLogoImage">College Logo</label>
                                <input type="file" class="form-control" id="CollegeLogoImage" name="CollegeLogoImage" required>
                            </div>

                            <div class="form-group">
                                <label for="CollegeName">College Name</label>
                                <input type="text" class="form-control" id="CollegeName" name="CollegeName" required>
                            </div>

                            <div class="form-group">
                                <label for="EmailId">Email ID</label>
                                <input type="email" class="form-control" id="EmailId" name="EmailId" required>
                            </div>

                            <div class="form-group">
                                <label for="InstituteCode">Institute Code</label>
                                <input type="text" class="form-control" id="InstituteCode" name="InstituteCode" required>
                            </div>

                            <div class="form-group">
                                <label for="PhoneNo">Phone Number</label>
                                <input type="tel" class="form-control" id="PhoneNo" name="PhoneNo" maxlength="10" required>
                            </div>

                            <div class="form-group">
                                <label for="EstablishYear">Establish Year</label>
                                <input type="number" class="form-control" id="EstablishYear" name="EstablishYear" min="1800" max="2100" required>
                            </div>

                            <div class="form-group">
                                <label for="Address">Address</label>
                                <textarea class="form-control" id="Address" name="Address" rows="3" required></textarea>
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
</div>
""")
import footer
