#!C:\Python310\python.exe
import cgi, cgitb, os
cgitb.enable()
print("Content-Type: text/html\n")
print('''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Welcome Page</title>
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <style>
    body {
      font-family: Arial, sans-serif;
      background: #f4f6f8;
      color: #333;
      display: flex;
      justify-content: center;
      align-items: center;
      height: 100vh;
      margin: 0;
    }
    .box {
      background: #fff;
      border-radius: 8px;
      box-shadow: 0 4px 15px rgba(0,0,0,0.1);
      text-align: center;
      padding: 40px 30px;
      width: 90%;
      max-width: 400px;
    }
    h1 {
      color: #0078D7;
      margin-bottom: 10px;
    }
    p {
      font-size: 15px;
      margin-bottom: 20px;
    }
    a {
      display: inline-block;
      padding: 10px 20px;
      background: #0078D7;
      color: #fff;
      text-decoration: none;
      border-radius: 5px;
    }
    a:hover {
      background: #005fa3;
    }
  </style>
</head>
<body>
  <div class="box">
    <h1>Welcome</h1>
    <p>This is a simple test page served from Python CGI.</p>
    <a href="/">Go to Home</a>
  </div>
</body>
</html>
''')