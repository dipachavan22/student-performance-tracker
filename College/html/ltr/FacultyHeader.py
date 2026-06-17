#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import mysql.connector
import os
import http.cookies
import cgitb
cgitb.enable()

print("Content-Type:text/html\n")

# ---------------- Fetch session cookie ----------------
cookie = http.cookies.SimpleCookie()
cookie.load(os.environ.get("HTTP_COOKIE", ""))
faculty_id = cookie.get("faculty_id")
faculty_id_value = faculty_id.value if faculty_id else None

# ---------------- Initialize variables ----------------
faculty_data = None
college_data = None
is_class_teacher = False

# ---------------- Fetch Faculty and College Details ----------------
if faculty_id_value:
    try:
        mydb = mysql.connector.connect(
            host="localhost",
            user="",
            password="",
            database="college",
            ssl_disabled=True,
            use_pure=True
        )
        mycursor = mydb.cursor(dictionary=True)

        # faculty details
        mycursor.execute("""
            SELECT 
                f.FirstName, 
                f.LastName, 
                d.DesignationName AS Designation, 
                f.Photo
            FROM addfaculties f
            JOIN designationmaster d 
                ON f.Designation = d.id
            WHERE f.id = %s
        """, (faculty_id.value,))

        faculty_data = mycursor.fetchone()   # ✅ FIXED LINE added here

        # college logo details
        mycursor.execute("SELECT id, CollegeLogoImage, CollegeName FROM collegemaster ORDER BY id DESC LIMIT 1")
        college_data = mycursor.fetchone()

        # Check if faculty is class teacher
        if faculty_data:
            mycursor.execute("""
                SELECT COUNT(*) AS ct_count 
                FROM facultiesallotment 
                WHERE FirstName=%s AND LastName=%s AND ClassTeacher='Yes'
            """, (faculty_data['FirstName'], faculty_data['LastName']))
            result = mycursor.fetchone()
            if result and result['ct_count'] > 0:
                is_class_teacher = True

    except Exception as e:
        print(f"<p>Error: {str(e)}</p>")
    finally:
        if 'mycursor' in locals(): mycursor.close()
        if 'mydb' in locals(): mydb.close()

# ---------------- Prepare Faculty Data ----------------
if faculty_data:
    fullname = f"{faculty_data['FirstName']} {faculty_data['LastName']}"
    designation = faculty_data["Designation"]
    photo = f"/College/html/ltr/upload/faculty/{faculty_id_value}/{faculty_data['Photo']}"
else:
    fullname = "Guest User"
    designation = "Institute"
    photo = "/College/html/ltr/image/default.png"

# ---------------- Prepare College Logo ----------------
if college_data:
    college_logo = f"/College/html/ltr/upload/college/{college_data['id']}/{college_data['CollegeLogoImage']}"
    college_name = college_data["CollegeName"]
else:
    college_logo = "/College/html/ltr/image/collegelogo1.png"
    college_name = "My College"


# ---------------- HEADER HTML ----------------

print("""
<!DOCTYPE html>
<html dir="ltr" lang="en">
<!-- Mirrored from themedesigner.in/demo/wrappixel/admin-template/xtreme/html/ltr/form-basic.html by HTTrack Website Copier/3.x [XR&CO'2014], Wed, 06 Jun 2018 05:49:08 GMT -->
<head>
    <meta charset="utf-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <!-- Tell the browser to be responsive to screen width -->
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="description" content="">
    <meta name="author" content="">
    <!-- Favicon icon -->
    <link rel="icon" type="image/png" sizes="16x16" href="../../assets/images/favicon.png">
    <title>Xtreme admin Template - The Ultimate Multipurpose admin template</title>
    <!-- Custom CSS -->
    <link href="../../dist/css/style.min.css" rel="stylesheet">
      
   
      <!-- DataTables Core CSS -->
      <link rel="stylesheet" href="https://cdn.datatables.net/1.11.3/css/jquery.dataTables.min.css">

      <!-- Buttons Extension CSS -->
      <link rel="stylesheet" href="https://cdn.datatables.net/buttons/1.7.1/css/buttons.dataTables.min.css">
   
      
    <!-- HTML5 Shim and Respond.js IE8 support of HTML5 elements and media queries -->
    <!-- WARNING: Respond.js doesn't work if you view the page via file:// -->
    <!--[if lt IE 9]>
      <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.7.0/css/font-awesome.min.css">
      <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.4.0/css/font-awesome.css" integrity="sha512-DD6Lm09YDHzhW3K4eLJ9Y7sFrBwtCF+KuSWOLYFqKsZ6RX4ifCu9vWqM4R+Uy++aBWe6wD4csgQRzGKp5vP6tg==" crossorigin="anonymous" referrerpolicy="no-referrer" />
      <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.0.0/css/font-awesome.css" integrity="sha512-72McA95q/YhjwmWFMGe8RI3aZIMCTJWPBbV8iQY3jy1z9+bi6+jHnERuNrDPo/WGYEzzNs4WdHNyyEr/yXJ9pA==" crossorigin="anonymous" referrerpolicy="no-referrer" />
    <script src="https://oss.maxcdn.com/libs/html5shiv/3.7.0/html5shiv.js"></script>
    <script src="https://oss.maxcdn.com/libs/respond.js/1.4.2/respond.min.js"></script>
<![endif]-->
</head>

<body>
    <!-- ============================================================== -->
    <!-- Preloader - style you can find in spinners.css -->
    <!-- ============================================================== -->
    <div class="preloader">
        <div class="lds-ripple">
            <div class="lds-pos"></div>
            <div class="lds-pos"></div>
        </div>
    </div>
    <!-- ============================================================== -->
    <!-- Main wrapper - style you can find in pages.scss -->
    <!-- ============================================================== -->
    <div id="main-wrapper">
        <!-- ============================================================== -->
        <!-- Topbar header - style you can find in pages.scss -->
        <!-- ============================================================== -->
        <header class="topbar">
            <nav class="navbar top-navbar navbar-expand-md navbar-dark">
                <div class="navbar-header">
                    <!-- This is for the sidebar toggle which is visible on mobile only -->
                    <a class="nav-toggler waves-effect waves-light d-block d-md-none" href="javascript:void(0)"><i class="ti-menu ti-close"></i></a>
                    <!-- ============================================================== -->
                    <!-- Logo -->
                    <!-- ============================================================== -->
                    <a class="navbar-brand" href="index.html">
                        <!-- Logo icon -->
                        <b class="logo-icon">
                            <!--You can put here icon as well // <i class="wi wi-sunset"></i> //-->
                            <!-- Dark Logo icon -->
                            <img src="../../assets/images/logo-icon.png" alt="homepage" class="dark-logo" />
                            <!-- Light Logo icon -->
                            
                        </b>
                        <!--End Logo icon -->
                        <!-- Logo text -->
                        <span class="logo-text">
                             <!-- dark Logo text -->
                             """)
print(f"""
                             <!-- Light Logo text -->    
                             <img  src="{college_logo}" style="height:60px; widht:200px" class="light-logo" alt="homepage" />
                        </span>
                    </a>
                    <!-- ============================================================== -->
                    <!-- End Logo -->
                    <!-- ============================================================== -->
                    <!-- ============================================================== -->
                    <!-- Toggle which is visible on mobile only -->
                    <!-- ============================================================== -->
                    <a class="topbartoggler d-block d-md-none waves-effect waves-light" href="javascript:void(0)" data-toggle="collapse" data-target="#navbarSupportedContent" aria-controls="navbarSupportedContent" aria-expanded="false" aria-label="Toggle navigation"><i class="ti-more"></i></a>
                </div>
                <!-- ============================================================== -->
                <!-- End Logo -->
                <!-- ============================================================== -->
                <div class="navbar-collapse collapse" id="navbarSupportedContent">
                    <!-- ============================================================== -->
                    <!-- toggle and nav items -->
                    <!-- ============================================================== -->
                    <ul class="navbar-nav float-left mr-auto">
                        <li class="nav-item d-none d-md-block"><a class="nav-link sidebartoggler waves-effect waves-light" href="javascript:void(0)" data-sidebartype="mini-sidebar"><i class="mdi mdi-menu font-24"></i></a></li>
                        <!-- ============================================================== -->
                        <!-- mega menu -->
                        <!-- ============================================================== -->
                        <li class="nav-item dropdown mega-dropdown"><a class="nav-link dropdown-toggle waves-effect waves-dark" href="#" data-toggle="dropdown" aria-haspopup="true" aria-expanded="false">
                            
                        </li>
                        <!-- ============================================================== -->
                        <!-- End mega menu -->
                        <!-- ============================================================== -->
                        <!-- ============================================================== -->
                        <!-- create new -->
                        <!-- ============================================================== -->
                        <li class="nav-item dropdown">
                            
                        </li>
                        <!-- ============================================================== -->
                        <!-- Search -->
                        <!-- ============================================================== -->
                        <li class="nav-item search-box"> 
                            <h1>{college_name}</h1>
                        </li>
                    </ul>
                    """)
print("""
                    <!-- ============================================================== -->
                    <!-- Right side toggle and nav items -->
                    <!-- ============================================================== -->
                    <ul class="navbar-nav float-right">
                        <!-- ============================================================== -->
                        <!-- create new -->
                        <!-- ============================================================== -->
                        <li class="nav-item dropdown">
                           
                        </li>
                        <!-- ============================================================== -->
                        <!-- Comment -->
                        <!-- ============================================================== -->
                        <li class="nav-item dropdown">
                            
                                    </li>
                                    <li>
                        </li>
                        <!-- ============================================================== -->
                        <!-- End Comment -->
                        <!-- ============================================================== -->
                        <!-- ============================================================== -->
                        <!-- Messages -->
                        <!-- ============================================================== -->
                        <li class="nav-item dropdown">
                           
                        </li>
                        <!-- ============================================================== -->
                        <!-- End Messages -->
                        <!-- ============================================================== -->
                        <!-- ============================================================== -->
                        <!-- User profile and search -->
                        <!-- ============================================================== -->
        """)
print(f"""
                        
                        <li class="nav-item dropdown">
                            <a class="nav-link dropdown-toggle text-muted waves-effect waves-dark pro-pic" href="#" data-toggle="dropdown" aria-haspopup="true" aria-expanded="false"><img src="{photo}" alt="user" class="rounded-circle" width="31"></a>
                            <div class="dropdown-menu dropdown-menu-right user-dd animated flipInY">
                                <span class="with-arrow"><span class="bg-primary"></span></span>
                                <div class="d-flex no-block align-items-center p-15 bg-primary text-white m-b-10">
                                    <div class=""><img src="{photo}" alt="user" class="img-circle" width="60"></div>
                                    <div class="m-l-10">
                                        <h4 class="m-b-0">{designation}</h4>
                                        <p class=" m-b-0">{fullname}</p>
                                    </div>
                                </div>
                                <a class="dropdown-item" href="MyAccount.py"><i class="ti-user m-r-5 m-l-5"></i> My Profile</a>
                                <div class="dropdown-divider"></div>
                                <a class="dropdown-item" href="javascript:void(0)"><i class="ti-settings m-r-5 m-l-5"></i> Account Setting</a>
                                <div class="dropdown-divider"></div>
                                <a class="dropdown-item" href="AdminLogout.py"><i class="fa fa-power-off m-r-5 m-l-5"></i> Logout</a>
                                
                            </div>
                        </li>
                        <!-- ============================================================== -->
                        <!-- User profile and search -->
                        <!-- ============================================================== -->
                    </ul>
                </div>
            </nav>
        </header>
        <!-- ============================================================== -->
        <!-- End Topbar header -->
        <!-- ============================================================== -->
        <!-- ============================================================== -->
        <!-- Left Sidebar - style you can find in sidebar.scss  -->
        <!-- ============================================================== -->
        <aside class="left-sidebar">
            <!-- Sidebar scroll-->
            <div class="scroll-sidebar">
                <!-- Sidebar navigation-->
                <nav class="sidebar-nav">
                    <ul id="sidebarnav">
                        <!-- User Profile-->
                        <li>
                            <!-- User Profile-->
                            <div class="user-profile d-flex no-block dropdown m-t-20" style="margin-top:50px">
                                <div class="user-pic"><img src="{photo}" alt="users" class="rounded-circle" width="40" /></div>
                                <div class="user-content hide-menu m-l-10">
                                    <a href="javascript:void(0)" class="" id="Userdd" role="button" data-toggle="dropdown" aria-haspopup="true" aria-expanded="false">
                                        <h5 class="m-b-0 user-name font-medium">{designation}</h5>
                                        <span class="op-5 user-email">{fullname}</span>
                                    </a>
                                    <div class="dropdown-menu dropdown-menu-right" aria-labelledby="Userdd">
                                        <a class="dropdown-item" href="javascript:void(0)"><i class="ti-user m-r-5 m-l-5"></i> My Profile</a>
                                        <a class="dropdown-item" href="javascript:void(0)"><i class="ti-wallet m-r-5 m-l-5"></i> My Balance</a>
                                        <a class="dropdown-item" href="javascript:void(0)"><i class="ti-email m-r-5 m-l-5"></i> Inbox</a>
                                        <div class="dropdown-divider"></div>
                                        <a class="dropdown-item" href="javascript:void(0)"><i class="ti-settings m-r-5 m-l-5"></i> Account Setting</a>
                                        <div class="dropdown-divider"></div>
                                        <a class="dropdown-item" href="javascript:void(0)"><i class="fa fa-power-off m-r-5 m-l-5"></i> Logout</a>
                                    </div>
                                </div>
                            </div>

""")

if is_class_teacher:
    # Show all sidebar items
    print("""
                            <!-- End User Profile-->
                        </li>
                        <li class="p-15 m-t-10"><a href="javascript:void(0)" class="btn btn-block create-btn text-white no-block d-flex align-items-center"><i class="fa fa-plus-square"></i> <span class="hide-menu m-l-5"> Faculty Panel</span> </a></li>
                        <!-- User Profile-->
                        
                        <li class="sidebar-item"> <a class="sidebar-link has-arrow waves-effect waves-dark" href="javascript:void(0)" aria-expanded="false"><i class="mdi mdi-view-dashboard"></i><span class="hide-menu">Student Master </span></a>
                            <ul aria-expanded="false" class="collapse  first-level">
                                <li class="sidebar-item"><a href="StudentAdd.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu"> Student Master Form </span></a></li>
                                <li class="sidebar-item"><a href="StudentList.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu"> Student Master List </span></a></li>
                            </ul> 
                            
                        </li>
                        <li class="sidebar-item"> <a class="sidebar-link has-arrow waves-effect waves-dark" href="javascript:void(0)" aria-expanded="false"><i class="mdi mdi-view-dashboard"></i><span class="hide-menu">Assignment Master  </span></a>
                            <ul aria-expanded="false" class="collapse  first-level">
                                <li class="sidebar-item"><a href="AssignmentMaster.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu"> Assignment Master Form </span></a></li>
                                <li class="sidebar-item"><a href="AssignmentMasterList.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu"> Assignment Master  List </span></a></li>
                            </ul> 
                            
                        </li>
                        <li class="sidebar-item"> <a class="sidebar-link has-arrow waves-effect waves-dark" href="javascript:void(0)" aria-expanded="false"><i class="mdi mdi-view-dashboard"></i><span class="hide-menu">Syllabus Master  </span></a>
                            <ul aria-expanded="false" class="collapse  first-level">
                                <li class="sidebar-item"><a href="SyllabusMaster.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu">Syllabus Master Form </span></a></li>
                                <li class="sidebar-item"><a href="SyllabusMasterList.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu"> Syllabus Master List </span></a></li>
                            </ul> 
                            
                        </li>
                        <li class="sidebar-item"> <a class="sidebar-link has-arrow waves-effect waves-dark" href="javascript:void(0)" aria-expanded="false"><i class="mdi mdi-view-dashboard"></i><span class="hide-menu">Exam Time Table</span></a>
                            <ul aria-expanded="false" class="collapse  first-level">
                                <li class="sidebar-item"><a href="ExamTimeTable.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu">Exam Time Table Form </span></a></li>
                                <li class="sidebar-item"><a href="ExamTimeTableList.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu"> Exam Time Table List </span></a></li>
                            </ul> 
                            
                        </li>
                        <li class="sidebar-item"> <a class="sidebar-link has-arrow waves-effect waves-dark" href="javascript:void(0)" aria-expanded="false"><i class="mdi mdi-view-dashboard"></i><span class="hide-menu">Exam Question Paper</span></a>
                            <ul aria-expanded="false" class="collapse  first-level">
                                <li class="sidebar-item"><a href="ExamQuestionPaper.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu">Exam Question Paper Form </span></a></li>
                                <li class="sidebar-item"><a href="ExamQuestionPaperList.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu">Exam Question Paper List </span></a></li>
                            </ul> 
                            
                        </li>
                        <li class="sidebar-item"> <a class="sidebar-link has-arrow waves-effect waves-dark" href="javascript:void(0)" aria-expanded="false"><i class="mdi mdi-view-dashboard"></i><span class="hide-menu">Student Marks Master </span></a>
                            <ul aria-expanded="false" class="collapse  first-level">
                                <li class="sidebar-item"><a href="StudentMarks.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu"> Student Marks Master Form </span></a></li>
                                <li class="sidebar-item"><a href="StudentMarksList.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu"> Student Marks Master List </span></a></li>
                            </ul> 
                            
                        </li>
                        <li class="sidebar-item"> <a class="sidebar-link has-arrow waves-effect waves-dark" href="javascript:void(0)" aria-expanded="false"><i class="mdi mdi-view-dashboard"></i><span class="hide-menu">Student Lecture Attendances</span></a>
                            <ul aria-expanded="false" class="collapse  first-level">
                                <li class="sidebar-item"><a href="studentlectureattendanceadd.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu"> Student Lecture Attendances Form </span></a></li>
                                <li class="sidebar-item"><a href="StudentLectureAttendanceList.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu"> Student Lecture Attendances List </span></a></li>
                            </ul> 
                            
                        </li>
                        <li class="sidebar-item"> <a class="sidebar-link has-arrow waves-effect waves-dark" href="javascript:void(0)" aria-expanded="false"><i class="mdi mdi-view-dashboard"></i><span class="hide-menu">Student Practical Attendances</span></a>
                            <ul aria-expanded="false" class="collapse  first-level">
                                <li class="sidebar-item"><a href="StudentPracticalAttendance.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu"> Student Practical Attendances Form </span></a></li>
                                <li class="sidebar-item"><a href="StudentPracticalAttendanceList.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu"> Student Practical Attendances List </span></a></li>
                            </ul> 
                            
                        </li>
                        <li class="sidebar-item"> <a class="sidebar-link has-arrow waves-effect waves-dark" href="javascript:void(0)" aria-expanded="false"><i class="mdi mdi-view-dashboard"></i><span class="hide-menu">Student Inquiry</span></a>
                            <ul aria-expanded="false" class="collapse  first-level">
                                <li class="sidebar-item"><a href="InquiryListFaculty.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu"> Student Inquiry</span></a></li>
                            </ul> 
                            
                        </li>
          
         
          
            """)
else:
    # Show only Student Master
    print("""
                <li class="sidebar-item"> 
                    <a class="sidebar-link has-arrow" href="javascript:void(0)">
                        <i class="mdi mdi-view-dashboard"></i><span class="hide-menu">Student Master</span>
                    </a>
                    <ul class="collapse first-level">
                        <li class="sidebar-item"><a href="StudentList.py" class="sidebar-link"><i class="mdi mdi-adjust"></i> Student Master List </a></li>
                    </ul> 
                </li>
    """)
print("""
                        <li class="sidebar-item">
                            <a class="sidebar-link has-arrow" href="javascript:void(0)"><i class="mdi mdi-view-dashboard"></i><span class="hide-menu">LOGOUT</span></a>
                            <ul class="collapse first-level" style="margin-left:40px;">
                                <li><a href="AdminLogout.py" class="sidebar-link">Logout</a></li>
                            </ul>
                        </li>
                        <li class="sidebar-item"> <a class="sidebar-link has-arrow waves-effect waves-dark" href="javascript:void(0)" aria-expanded="false"><i class="mdi mdi-view-dashboard"></i><span class="hide-menu">Dashboard</span></a>
                            <ul aria-expanded="false" class="collapse  first-level">
                                <li class="sidebar-item"><a href="FacultyDashboard.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu">Dashboard</span></a></li>
                                
                            </ul> 
                            
                        </li>
                        <li class="sidebar-item"> <a class="sidebar-link has-arrow waves-effect waves-dark" href="javascript:void(0)" aria-expanded="false"><i class="mdi mdi-view-dashboard"></i><span class="hide-menu">Reports</span></a>
                            <ul aria-expanded="false" class="collapse  first-level">
                                <li class="sidebar-item"><a href="StudentList.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu"> Student Master List </span></a></li>
                                <li class="sidebar-item"><a href="AssignmentMasterList.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu"> Assignment Master  List </span></a></li>
                                <li class="sidebar-item"><a href="SyllabusMasterList.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu"> Syllabus Master List </span></a></li>
                                <li class="sidebar-item"><a href="ExamTimeTableList.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu"> Exam Time Table List </span></a></li>
                                <li class="sidebar-item"><a href="ExamQuestionPaperList.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu">Exam Question Paper List </span></a></li>
                                <li class="sidebar-item"><a href="StudentMarksList.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu"> Student Marks Master List </span></a></li>
                                <li class="sidebar-item"><a href="StudentLectureAttendanceList.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu"> Student Lecture Attendances List </span></a></li>
                                <li class="sidebar-item"><a href="StudentPracticalAttendanceList.py" class="sidebar-link"><i class="mdi mdi-adjust"></i><span class="hide-menu"> Student Practical Attendances List </span></a></li>

                            </ul> 
                            
                        </li>
                        <li class="sidebar-item">
                            <a class="sidebar-link has-arrow waves-effect waves-dark" href="javascript:void(0)" aria-expanded="false">
                                <i class="ti-settings m-r-5 m-l-5"></i>
                                <span class="hide-menu">Account Setting</span>
                            </a>
                            <ul aria-expanded="false" class="collapse first-level">
                                <li class="sidebar-item">
                                <a href="ChangePassword.py" class="sidebar-link">
                                    <i class="ti-key m-r-5 m-l-5"></i>
                                    <span class="hide-menu">Change Password</span>
                                </a>
                                </li>
                            </ul>
                        </li>
                             
                </nav>
                <!-- End Sidebar navigation -->
            </div>
            <!-- End Sidebar scroll-->
        </aside>
        <!-- ============================================================== -->
        <!-- End Left Sidebar - style you can find in sidebar.scss  -->
        <!-- ============================================================== -->
      


       <!-- customizer Panel -->
    <!-- ============================================================== -->
    <div class="chat-windows"></div>
    <!-- ============================================================== -->
    <!-- All Jquery -->
    <!-- ============================================================== -->
    <script src="../../assets/libs/jquery/dist/jquery.min.js"></script>
    <!-- Bootstrap tether Core JavaScript -->
    <script src="../../assets/libs/popper.js/dist/umd/popper.min.js"></script>
    <script src="../../assets/libs/bootstrap/dist/js/bootstrap.min.js"></script>
    <!-- apps -->
    <script src="../../dist/js/app.min.js"></script>
    <script src="../../dist/js/app.init.js"></script>
    <script src="../../dist/js/app-style-switcher.js"></script>
    <!-- slimscrollbar scrollbar JavaScript -->
    <script src="../../assets/libs/perfect-scrollbar/dist/perfect-scrollbar.jquery.min.js"></script>
    <script src="../../assets/extra-libs/sparkline/sparkline.js"></script>
    <!--Wave Effects -->
    <script src="../../dist/js/waves.js"></script>
    <!--Menu sidebar -->
    <script src="../../dist/js/sidebarmenu.js"></script>
    <!--Custom JavaScript -->
    <script src="../../dist/js/custom.min.js"></script>
    <script>
    $(document).ready(function(){
    $('.has-arrow').on('click', function(){
        $(this).next('.collapse').toggleClass('show');
    });
    });
    </script>



<!-- Mirrored from themedesigner.in/demo/wrappixel/admin-template/xtreme/html/ltr/form-basic.html by HTTrack Website Copier/3.x [XR&CO'2014], Wed, 06 Jun 2018 05:49:09 GMT -->
</html>

        
""")
