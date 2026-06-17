#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import sys
import os
import cgi
import cgitb
import StudentHeader
cgitb.enable()

print(f"""
<style>
body {{
    background-color: #f5f7fa;
    font-family: 'Segoe UI', sans-serif;
    margin: 0;
    padding: 0;
}}
#inquiryCard {{
    background: linear-gradient(135deg, #ff2f80, #e6005e);
      width: 60%;
    height: 120px;
      margin: 60px auto;
    
}}

h2.welcome-title {{
   text-align: center;
    font-size: 2.6rem;
    font-weight: 800;
    margin-top: 40px;
    letter-spacing: 1px;
    background: linear-gradient(135deg, #ff2f80, #6a11cb);
    -webkit-background-clip: text;
    color: transparent;
    text-shadow: 2px 2px 10px rgba(0,0,0,0.15);

    position: relative;
    display: block;     
    margin-left: auto;  
    margin-right: auto;

    animation: fadeInDown 1s ease-out;
}}

/* underline glow */
h2.welcome-title::after {{
    content: "";
    width: 80%;
    height: 4px;
    background: linear-gradient(90deg, #ff2f80, #6a11cb);
    position: absolute;
    bottom: -8px;
    left: 10%;
    border-radius: 10px;
    animation: growLine 1.2s ease-out;
       
}}

/* animations */
@keyframes fadeInDown {{
    from {{
        opacity: 0;
        transform: translateY(-25px);
    }}
    to {{
        opacity: 1;
        transform: translateY(0);
    }}
}}

@keyframes growLine {{
    from {{
        width: 0;
    }}
    to {{
        width: 80%;
    }}
}}
.panel-container {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 25px;
    max-width: 1100px;
    margin: 60px auto;
    padding: 20px;
}}

.card-option {{
    width: 100%;
    height: 180px;
    color: white;
    text-align: center;
    padding: 25px 15px;
    border-radius: 15px;
    font-size: 20px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.3s ease;
    box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    display: flex;
    align-items: center;
    justify-content: center;
    word-wrap: break-word;
      animation: zoomInDown 1s;
}}

.card-option:hover {{
    transform: translateY(-6px);
    box-shadow: 0 8px 16px rgba(0,0,0,0.3);
}}

#marksCard {{ background: linear-gradient(135deg, #ff7b7b, #ff3d00); }}
#attendanceCard {{ background: linear-gradient(135deg, #00c6ff, #0072ff); }}
#syllabusCard {{ background: linear-gradient(135deg, #42e695, #3bb2b8); }}
#assignmentCard {{ background: linear-gradient(135deg, #f7971e, #ffd200); }}
#timetableCard {{ background: linear-gradient(135deg, #a770ef, #cf8bf3); }}
#subjectCard {{ background: linear-gradient(135deg, #ff6a88, #ff99ac); }}

/* Responsive */
@media (max-width: 992px) {{
    .panel-container {{
        grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
        gap: 20px;
    }}
}}
@media (max-width: 768px) {{
    .panel-container {{
        grid-template-columns: repeat(2, 1fr);
        margin: 30px 10px;
    }}
    .card-option {{
        height: 110px;
        font-size: 18px;
        padding: 20px;
    }}
}}
@media (max-width: 576px) {{
    .panel-container {{
        grid-template-columns: 1fr;
        gap: 15px;
        margin: 20px 10px;
    }}
    .card-option {{
        height: 100px;
        font-size: 16px;
    }}
}}
</style>
      <!-- ✅ Page Title -->
<h2 class="welcome-title">🎓 Welcome to Student Panel</h2>

<div class="panel-container">
    <div class="card-option" onclick="openPage('MarksList.py')" id="marksCard">🧾 Marks List</div>
    <div class="card-option" onclick="openPage('AssignmentsList.py')" id="attendanceCard">📝 Assignment</div>
    <div class="card-option" onclick="openPage('SyllabusList.py')" id="syllabusCard">📘 Syllabus</div>
    <div class="card-option" onclick="openPage('AttendanceMaster.py')" id="assignmentCard">📋 Attendance Master</div>
    <div class="card-option" onclick="openPage('TimeTableList.py')" id="timetableCard">🕒 Exam Time Table</div>
    <div class="card-option" onclick="openPage('StudentSubjectList.py')" id="subjectCard">📚 Subjects</div>
</div>
       <!-- Enqury form -->
      
      <div class="card-option animate__animated animate__zoomInDown"
     onclick="openInquiry()"
     id="inquiryCard">
  <h2>If You Have Any Query-👉Tap Me</h2>
</div>

<script src="std.js"></script>
      
    
    <div class="card-option animate__animated animate__zoomInDown" onclick="openPage('InquiryListStudent.py')" id="inquiryCard"> <h2>💬 Your Inquiry List & Updates</h2> </div>



<script>
function openPage(url) {{
    // Get student ID from localStorage
    let sid = localStorage.getItem("id");
    if (sid) {{
        // If URL already has ?, append with &
        if (url.includes("?")) {{
            window.location.href = url + "&id=" + sid;
        }} else {{
            window.location.href = url + "?id=" + sid;
        }}
    }} else {{
        // If no student ID found, open normally
        window.location.href = url;
    }}
}}
</script>
""")

import StudentFooter
