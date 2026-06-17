#!C:\Python310\python.exe
#!/usr/bin/env python3
import cgi
import cgitb
import qrcode
import io
import base64
import os
import html
from urllib.parse import unquote_plus
cgitb.enable()


form = cgi.FieldStorage()
url = ''
if "url" in form:
    url = form.getfirst("url", "")
else:
    qs = os.environ.get('QUERY_STRING', '')
    for part in qs.split('&'):
        if part.startswith('url='):
            url = unquote_plus(part.split('=', 1)[1])

if not url:
    print("Content-Type: text/html\n")
    print("<html><body><p>No URL provided. Go back and enter one.</p>")
    print('<p><a href="/">Back</a></p></body></html>')
    raise SystemExit

# Generate QR
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_M,
    box_size=8,
    border=2,
)
qr.add_data(url)
qr.make(fit=True)
img = qr.make_image(fill_color="black", back_color="white")

# Convert to base64 PNG
buf = io.BytesIO()
img.save(buf, format='PNG')
b64 = base64.b64encode(buf.getvalue()).decode('ascii')

escaped_url = html.escape(url)

print("Content-Type: text/html\n")
print(f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>QR for {escaped_url}</title>
  <style>
    body {{
      font-family: Arial, sans-serif;
      background: #f9fafb;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      height: 100vh;
      margin: 0;
    }}
    .container {{
      text-align: center;
      background: #fff;
      padding: 30px 40px;
      border-radius: 10px;
      box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }}
    img {{
      margin: 15px 0;
      width: 200px;
      height: 200px;
    }}
    a.button, button {{
      background: #0078D7;
      color: white;
      padding: 10px 20px;
      border: none;
      border-radius: 6px;
      text-decoration: none;
      cursor: pointer;
    }}
    a.button:hover, button:hover {{
      background: #005fa3;
    }}
  </style>
</head>
<body>
  <div class="container">
    <h2>QR for:</h2>
    <!--<p><a href="{escaped_url}" target="_blank">{escaped_url}</a></p>-->
    <img id="qrImg" alt="QR code" src="data:image/png;base64,{b64}" />
    <br>
    <button id="downloadBtn">Download QR</button>
    <p><a href="/" class="button">Generate Another</a></p>
  </div>

  <script>
  document.getElementById("downloadBtn").addEventListener("click", () => {{
      const img = document.getElementById("qrImg");
      const a = document.createElement("a");
      a.href = img.src;
      a.download = "qr_code.png";
      a.click();
  }});
  </script>
</body>
</html>
""")

