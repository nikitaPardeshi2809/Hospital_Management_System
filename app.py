<!DOCTYPE html>
<html>
<head>
    <title>Hospital Management System</title>
    <style>
        body { font-family: Arial, sans-serif; background: #f4f6f9; margin: 0; }
        .header { background: #1f6f8b; color: white; text-align: center; padding: 20px; }
        .header h1 { margin: 0; font-size: 26px; }
        .header p { margin: 5px 0 0; font-size: 13px; opacity: 0.9; }
        .container { max-width: 1100px; margin: 30px auto; padding: 0 20px; }
        .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; margin-top: 20px; }
        .card { background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 5px rgba(0,0,0,0.08); }
        .card h3 { color: #1f6f8b; margin: 0 0 8px; font-size: 16px; }
        .card p { color: #666; font-size: 13px; margin: 0 0 15px; }
        .btn { background: #1f6f8b; color: white; text-decoration: none; padding: 8px 16px; border-radius: 4px; font-size: 13px; display: inline-block; }
        .btn:hover { background: #165268; }
    </style>
</head>
<body>
    <div class="header">
        <h1>Hospital Management System</h1>
        <p>Admin Dashboard</p>
    </div>
    <div class="container">
        <h2>Welcome to Hospital Dashboard</h2>
        <div class="grid">
            <div class="card"><h3>Patient Registration</h3><p>Register new patients</p><a href="/register_patient" class="btn">Open</a></div>
            <div class="card"><h3>Doctor Registration</h3><p>Manage doctor details</p><a href="/register_doctor" class="btn">Open</a></div>
            <div class="card"><h3>View Patients</h3><p>View patient information</p><a href="/patients" class="btn">Open</a></div>
            <div class="card"><h3>View Doctors</h3><p>View doctor information</p><a href="/doctors" class="btn">Open</a></div>
            <div class="card"><h3>Book Appointment</h3><p>Manage appointments</p><a href="/book_appointment" class="btn">Open</a></div>
            <div class="card"><h3>View Appointments</h3><p>Check appointment details</p><a href="/appointments" class="btn">Open</a></div>
        </div>
    </div>
</body>
</html>
