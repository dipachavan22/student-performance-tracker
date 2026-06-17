#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import http.cookies as Cookie
import sys

sys.stdout.reconfigure(encoding='utf-8')

cookie = Cookie.SimpleCookie()
cookie["student_id"] = ""
cookie["student_id"]["path"] = "/"
cookie["student_id"]["expires"] = "Thu, 01 Jan 1970 00:00:00 GMT"

cookie["parent_id"] = ""
cookie["parent_id"]["path"] = "/"
cookie["parent_id"]["expires"] = "Thu, 01 Jan 1970 00:00:00 GMT"

print(cookie.output())
print("Content-Type:text/html; charset=utf-8\n")

print("""
<script>
    alert("You have been logged out successfully!");
    window.location.href='StudentParentLogin.py';
</script>
""")
