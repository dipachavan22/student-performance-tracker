#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")

import HODHeader

print("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Change Password</title>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
    <style>
        body {
            background-color: #f4f6f9;
        }
        .container {
            max-width: 500px;
            margin-top: 100px;
            background: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 0 15px rgba(0,0,0,0.1);
        }
        h3 {
            text-align: center;
            color: #001d62;
            margin-bottom: 25px;
        }
        .btn-primary {
            background-color: #001d62;
            border: none;
        }
        .btn-primary:hover {
            background-color: #0033a0;
        }
    </style>
</head>
<body>

<div class="page-wrapper">
    <div class="container">
        <h3>Change Password</h3>
        <form method="post" action="ChangePasswordAction.py">
            <div class="form-group">
                <label>Old Password</label>
                <input type="password" name="OldPassword" class="form-control" required>
            </div>
            <div class="form-group">
                <label>New Password</label>
                <input type="password" name="NewPassword" class="form-control" required pattern=".{6,}" title="Minimum 6 characters required">
            </div>
            <div class="form-group">
                <label>Confirm Password</label>
                <input type="password" name="ConfirmPassword" class="form-control" required>
            </div>
            <button type="submit" class="btn btn-primary btn-block">Update Password</button>
        </form>
    </div>
</div>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
""")

import footer
