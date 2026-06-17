#!C:/Python310/python.exe
# -*- coding: utf-8 -*-

import cgi, cgitb, mysql.connector
cgitb.enable()
import FacultyHeader

print("Content-Type: text/html\n")

form = cgi.FieldStorage()
sid = form.getvalue("sid")  # optional sid

# Database connection
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="college"
)
cur = con.cursor()

# Fetch all inquiries
if sid:
    query = "SELECT id, sid, subject, message, status, created_at FROM inquiries WHERE sid=%s ORDER BY id ASC"
    cur.execute(query, (sid,))
else:
    query = "SELECT id, sid, subject, message, status, created_at FROM inquiries ORDER BY id ASC"
    cur.execute(query)
rows = cur.fetchall()
print("""
<style>
body {
    font-family: 'Segoe UI', sans-serif;
    background: #f4f6f9;
    margin: 0;
    padding: 0;
}

.container {
    max-width: 1200px;
     margin: 90px auto 20px 250px;
    padding: 5px;
    background: #fff;
    border-radius: 12px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.1);
       overflow-x: auto;
       overflow-y: auto;
}

h2 {
    text-align: center;
    margin-bottom: 30px;
    color: #333;
}

.table-container {
    width: 98%;
    overflow-x: auto;
}

.table-custom {
    width: 100%;
    border-collapse: separate;
    border-spacing: 0 10px;
    text-align: center;
}

.table-custom th, .table-custom td {
    padding: 10px 6px;
}

.table-custom th {
    background: #4b49ac;
    color: white;
    font-weight: 600;
    border-radius: 8px 8px 0 0;
}

.table-custom td {
    background: #fefefe;
    border-top: 2px solid #e0e0e0;
    border-radius: 6px;
}

.table-custom tr:hover td {
    background: #f1f3ff;
    transition: 0.3s;
}

.status-pill {
    padding: 6px 14px;
    border-radius: 20px;
    font-weight: 600;
    color: #fff;
    display: inline-block;
}

.status-pending {
    background: #ff9800;
}

.status-solved {
    background: #4caf50;
}

.delete-btn {
    color: #e91e63;
    font-weight: bold;
    text-decoration: none;
}

.delete-btn:hover {
    text-decoration: underline;
    color: #ad1457;
}

select {
    padding: 4px 6px;
    border-radius: 6px;
    border: 1px solid #ccc;
    background: #fff;
    cursor: pointer;
}

@media (max-width: 768px) {
    .table-custom th, .table-custom td {
        padding: 6px 4px;
    }
}
</style>

<div class="container">
<h2>Inquiry List</h2>
<div class="table-container">
<table class="table-custom">
<tr>
    <th>ID</th>
    <th>SID</th>
    <th>Subject</th>
    <th>Message</th>
    <th>Status</th>
    <th>Created At</th>
    <th>Update Status</th>
    <th>Delete</th>
</tr>
""")

for row in rows:
    status_class = "status-pending" if row[4] == "Pending" else "status-solved"
    print(f"""
    <tr>
        <td>{row[0]}</td>
        <td>{row[1]}</td>
        <td>{row[2]}</td>
        <td>{row[3]}</td>
        <td><span class="status-pill {status_class}">{row[4]}</span></td>
        <td>{row[5]}</td>
        <td>
            <form action="InquiryStatusUpdate.py" method="get">
                <input type="hidden" name="id" value="{row[0]}">
                <input type="hidden" name="sid" value="{row[1]}">
                <select name="status" onchange="this.form.submit()">
                    <option value="Pending" {'selected' if row[4]=='Pending' else ''}>Pending</option>
                    <option value="Solved" {'selected' if row[4]=='Solved' else ''}>Solved</option>
                </select>
            </form>
        </td>
        <td>
            <a class="delete-btn" href="InquiryStatusDelete.py?id={row[0]}&sid={row[1]}" onclick="return confirm('Are you sure want to delete this inquiry?');">Delete</a>
        </td>
    </tr>
    """)

print("</table></div></div>")

import footer
