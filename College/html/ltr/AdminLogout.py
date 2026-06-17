#!C:/Python310/python.exe
import cgi #html support
import cgitb #errors html
cgitb.enable()
print("Content-Type:text/html\n")
print(f'''
    <script>
      localStorage.clear();
      alert(" Logout  Successfully!");
      location.href="AdminLogin.py";
    </script>''')
