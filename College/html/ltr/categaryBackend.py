#!C:/Python310/python.exe
import cgi      # html support
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")
import os
form=cgi.FieldStorage()
# print(form)
fi=form['Image']
# print(fi)
fn=os.path.splitext(fi.filename)
# print(fn)
uploadFileName=fn[0]+fn[1]
# print(uploadFileName)
Name=form.getvalue("Name")
# print(Name)
Type=form.getvalue("Type")
# print(Type)
Description=form.getvalue("Description")
# print(Description)
import mysql.connector
mydb=mysql.connector.connect(
    host="localhost",
    user="",
    password="",
    database="college",
    ssl_disabled="True",
    use_pure="True"
)
mycursor=mydb.cursor()
query=f"""insert into categary(Image,Name,Type,Description) values('{uploadFileName}','{Name}','{Type}','{Description}')"""
# print(query)
mycursor.execute(query)
mydb.commit()
categary_id=mycursor.lastrowid
# print(categary_id)
upload_dir=f"C:/xampp/htdocs/FruitkhaCMS/html/ltr/upload/categary/{categary_id}"
# print(upload_dir)
os.makedirs(upload_dir,exist_ok=True)
file_path=os.path.join(upload_dir,uploadFileName)
# print(file_path)
open(file_path,"wb").write(fi.file.read())  
print(f"""
<script>
alert("Data Inserted")
location.href="categaryList.py"
</script>
""")