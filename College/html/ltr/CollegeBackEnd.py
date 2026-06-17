#!C:/Python310/python.exe
import cgi
import cgitb
import os
import mysql.connector

# Enable debugging
cgitb.enable()
print("Content-Type:text/html\n")

# ----------------------------
# Get form data
# ----------------------------
form = cgi.FieldStorage()

CollegeName = form.getvalue("CollegeName")
EmailId = form.getvalue("EmailId")
InstituteCode = form.getvalue("InstituteCode")
PhoneNo = form.getvalue("PhoneNo")
EstablishYear = form.getvalue("EstablishYear")
Address = form.getvalue("Address")

# File upload field check
if "CollegeLogoImage" not in form:
    print("<h3>Error: No file uploaded!</h3>")
    exit()

fileitem = form["CollegeLogoImage"]

# ----------------------------
# Validate file type
# ----------------------------
if fileitem.filename:
    _, ext = os.path.splitext(fileitem.filename)
    ext = ext.lower()

    if ext not in [".jpg", ".jpeg", ".png", ".gif"]:
        print(f"<h3>Error: Invalid file type '{ext}'. Only JPG, JPEG, PNG, GIF allowed!</h3>")
        exit()

    uploadFileName = "college_logo" + ext
else:
    print("<h3>Error: No file selected!</h3>")
    exit()

# ----------------------------
# Database connection
# ----------------------------
try:
    mydb = mysql.connector.connect(
        host="localhost",
        port="3306",
        user="",
        password="",
        database="college",   # <-- change to your DB name
        ssl_disabled=True,
        use_pure=True
    )
    mycursor = mydb.cursor()

    # Insert college record
    query = """
        INSERT INTO collegemaster 
        (CollegeLogoImage, CollegeName, EmailId, InstituteCode, PhoneNo, EstablishYear, Address)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """
    mycursor.execute(query, (uploadFileName, CollegeName, EmailId, InstituteCode, PhoneNo, EstablishYear, Address))
    mydb.commit()

    # Get inserted college ID
    college_id = mycursor.lastrowid

    # ----------------------------
    # Create folder and save image
    # ----------------------------
    upload_dir = f"C:/xampp/htdocs/College/html/ltr/upload/college/{college_id}"
    os.makedirs(upload_dir, exist_ok=True)

    file_path = os.path.join(upload_dir, uploadFileName)
    with open(file_path, "wb") as f:
        f.write(fileitem.file.read())

    # ----------------------------
    # Success message + redirect
    # ----------------------------
    print(f"""
    <script>
    alert("College added successfully!");
    location.href="CollegeList.py";
    </script>
    """)

except Exception as e:
    print(f"<h3 style='color:red;'>Error: {e}</h3>")

finally:
    try:
        mycursor.close()
        mydb.close()
    except:
        pass
