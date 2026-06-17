#!C:\Python310\python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, os
cgitb.enable()

print("Content-Type: text/html\n")

# -----------------------------
# Get ID from URL
# -----------------------------
form = cgi.FieldStorage()
user_id = form.getvalue("id", "")  # get ?id=5 from URL

# -----------------------------
# Print HTML page
# -----------------------------
print(f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>Generate QR Code</title>
  <style>
    body {{
      background: linear-gradient(135deg, #74ebd5 0%, #ACB6E5 100%);
      font-family: 'Segoe UI', sans-serif;
      display: flex;
      justify-content: center;
      align-items: center;
      height: 100vh;
      margin: 0;
    }}
    .container {{
      background: #fff;
      padding: 40px 50px;
      border-radius: 15px;
      box-shadow: 0 4px 20px rgba(0, 0, 0, 0.2);
      text-align: center;
      width: 420px;
      max-width: 90%;
    }}
    h2 {{
      color: #333;
      margin-bottom: 20px;
    }}
    form {{
      display: flex;
      flex-direction: column;
      gap: 15px;
    }}
    input[type="url"] {{
      padding: 10px 12px;
      border: 1px solid #ccc;
      border-radius: 8px;
      font-size: 15px;
      width: 100%;
      transition: 0.3s;
    }}
    input[type="url"]:focus {{
      border-color: #007bff;
      outline: none;
      box-shadow: 0 0 6px rgba(0, 123, 255, 0.3);
    }}
    button {{
      background-color: #007bff;
      color: white;
      border: none;
      padding: 10px;
      border-radius: 8px;
      font-size: 16px;
      cursor: pointer;
      transition: 0.3s;
    }}
    button:hover {{
      background-color: #0056b3;
    }}
    p {{
      margin-top: 20px;
      color: #555;
      font-size: 14px;
    }}
    a {{
      color: #007bff;
      text-decoration: none;
      font-weight: 500;
    }}
    a:hover {{
      text-decoration: underline;
    }}
    code {{
      background: #f1f1f1;
      padding: 3px 6px;
      border-radius: 4px;
    }}
    hr {{
      margin: 25px 0;
      border: none;
      border-top: 1px solid #ccc;
    }}
  </style>
</head>
<body>
  <div class="container">
    <h2>Generate QR Code for Link</h2>

    <form method="post" action="qrgenerate.py">
      <input type="url" name="url" placeholder="https://example.com" 
             value="http://192.168.29.2/College/html/ltr/stdscannerlogin.py?id={user_id}" required>
      <button type="submit">Generate QR</button>
    </form>

    <p>Or test with: <a href="/cgi-bin/qrgenerate.py?url=https://example.com&id={user_id}">Generate sample</a></p>

    <hr>
    <p>To open from mobile, visit: <code>http://&lt;LAN_IP&gt;/</code></p>
  </div>
</body>
</html>
""")
