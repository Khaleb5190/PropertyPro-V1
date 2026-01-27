from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from functools import wraps
from datetime import datetime, timedelta
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'
app.config['UPLOAD_FOLDER'] = 'static/uploads'

# Mock data for demonstration
USERS = {
    'admin@propertypro.com': {
        'password': 'admin123',
        'role': 'Manager',
        'name': 'Admin User'
    },
    'owner@propertypro.com': {
        'password': 'owner123',
        'role': 'Owner',
        'name': 'Property Owner'
    },
    'tenant@propertypro.com': {
        'password': 'tenant123',
        'role': 'Tenant',
        'name': 'John Tenant'
    }
}

# Mock properties data
PROPERTIES = [
    {'id': 1, 'name': 'Green Valley Apartments', 'location': 'Westlands, Nairobi', 'total_units': 20, 'occupied': 18},
    {'id': 2, 'name': 'Sunrise Estate', 'location': 'Kilimani, Nairobi', 'total_units': 15, 'occupied': 14},
]

# Mock units data
UNITS = [
    {'id': 1, 'property_id': 1, 'unit_number': 'A101', 'rent_amount': 45000, 'status': 'Occupied'},
    {'id': 2, 'property_id': 1, 'unit_number': 'A102', 'rent_amount': 45000, 'status': 'Occupied'},
    {'id': 3, 'property_id': 1, 'unit_number': 'A103', 'rent_amount': 50000, 'status': 'Vacant'},
]

# Mock tenants data
TENANTS = [
    {'id': 1, 'name': 'John Doe', 'email': 'john@example.com', 'phone': '+254712345678', 'unit': 'A101'},
    {'id': 2, 'name': 'Jane Smith', 'email': 'jane@example.com', 'phone': '+254723456789', 'unit': 'A102'},
]

# Mock payments data
PAYMENTS = [
    {'id': 1, 'tenant': 'John Doe', 'amount': 45000, 'date': '2026-01-05', 'status': 'Completed', 'mpesa_code': 'QA12BC3456'},
    {'id': 2, 'tenant': 'Jane Smith', 'amount': 45000, 'date': '2026-01-10', 'status': 'Completed', 'mpesa_code': 'QA12BC3457'},
    {'id': 3, 'tenant': 'John Doe', 'amount': 45000, 'date': '2026-02-05', 'status': 'Pending', 'mpesa_code': None},
]

# Mock maintenance data
MAINTENANCE = [
    {'id': 1, 'unit': 'A101', 'description': 'Leaking faucet in kitchen', 'status': 'In Progress', 'date': '2026-01-20', 'cost': 5000},
    {'id': 2, 'unit': 'A102', 'description': 'Broken window in bedroom', 'status': 'Open', 'date': '2026-01-25', 'cost': None},
]

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user' not in session:
            flash('Please log in to access this page.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def role_required(*roles):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if 'user' not in session:
                flash('Please log in to access this page.', 'warning')
                return redirect(url_for('login'))
            if session.get('role') not in roles:
                flash('You do not have permission to access this page.', 'danger')
                return redirect(url_for('dashboard'))
            return f(*args, **kwargs)
        return decorated_function
    return decorator

@app.route('/')
def index():
    if 'user' in session:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        if email in USERS and USERS[email]['password'] == password:
            session['user'] = email
            session['role'] = USERS[email]['role']
            session['name'] = USERS[email]['name']
            flash(f'Welcome back, {USERS[email]["name"]}!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid email or password.', 'danger')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        # Handle registration logic here
        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out successfully.', 'info')
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    role = session.get('role')
    
    # Calculate dashboard statistics
    total_revenue = sum(p['amount'] for p in PAYMENTS if p['status'] == 'Completed')
    pending_payments = sum(1 for p in PAYMENTS if p['status'] == 'Pending')
    total_units = sum(p['total_units'] for p in PROPERTIES)
    occupied_units = sum(p['occupied'] for p in PROPERTIES)
    occupancy_rate = (occupied_units / total_units * 100) if total_units > 0 else 0
    open_maintenance = sum(1 for m in MAINTENANCE if m['status'] in ['Open', 'In Progress'])
    
    stats = {
        'total_revenue': total_revenue,
        'pending_payments': pending_payments,
        'occupancy_rate': occupancy_rate,
        'open_maintenance': open_maintenance,
        'total_properties': len(PROPERTIES),
        'total_tenants': len(TENANTS)
    }
    
    if role == 'Manager':
        return render_template('dashboard_manager.html', stats=stats, properties=PROPERTIES, 
                             recent_payments=PAYMENTS[:5], maintenance=MAINTENANCE[:5])
    elif role == 'Owner':
        return render_template('dashboard_owner.html', stats=stats, properties=PROPERTIES,
                             recent_payments=PAYMENTS[:5])
    elif role == 'Tenant':
        tenant_payments = [p for p in PAYMENTS if p['tenant'] == session.get('name')]
        tenant_maintenance = [m for m in MAINTENANCE if m['unit'] == 'A101']  # Mock tenant unit
        return render_template('dashboard_tenant.html', payments=tenant_payments, 
                             maintenance=tenant_maintenance)
    
    return render_template('dashboard.html', stats=stats)

@app.route('/properties')
@login_required
@role_required('Manager', 'Owner')
def properties():
    return render_template('properties.html', properties=PROPERTIES)

@app.route('/properties/add', methods=['GET', 'POST'])
@login_required
@role_required('Manager')
def add_property():
    if request.method == 'POST':
        # Handle property addition logic
        flash('Property added successfully!', 'success')
        return redirect(url_for('properties'))
    
    return render_template('property_form.html', action='Add')

@app.route('/units')
@login_required
@role_required('Manager', 'Owner')
def units():
    return render_template('units.html', units=UNITS, properties=PROPERTIES)

@app.route('/units/add', methods=['GET', 'POST'])
@login_required
@role_required('Manager')
def add_unit():
    if request.method == 'POST':
        # Handle unit addition logic
        flash('Unit added successfully!', 'success')
        return redirect(url_for('units'))
    
    return render_template('unit_form.html', action='Add', properties=PROPERTIES)

@app.route('/tenants')
@login_required
@role_required('Manager', 'Owner')
def tenants():
    return render_template('tenants.html', tenants=TENANTS)

@app.route('/tenants/add', methods=['GET', 'POST'])
@login_required
@role_required('Manager')
def add_tenant():
    if request.method == 'POST':
        # Handle tenant addition logic
        flash('Tenant added successfully!', 'success')
        return redirect(url_for('tenants'))
    
    return render_template('tenant_form.html', action='Add', units=UNITS)

@app.route('/payments')
@login_required
def payments():
    if session.get('role') == 'Tenant':
        tenant_payments = [p for p in PAYMENTS if p['tenant'] == session.get('name')]
        return render_template('payments_tenant.html', payments=tenant_payments)
    
    return render_template('payments.html', payments=PAYMENTS)

@app.route('/payments/record', methods=['GET', 'POST'])
@login_required
@role_required('Manager')
def record_payment():
    if request.method == 'POST':
        # Handle payment recording logic
        flash('Payment recorded successfully!', 'success')
        return redirect(url_for('payments'))
    
    return render_template('payment_form.html', tenants=TENANTS)

@app.route('/maintenance')
@login_required
def maintenance():
    if session.get('role') == 'Tenant':
        tenant_maintenance = [m for m in MAINTENANCE if m['unit'] == 'A101']  # Mock
        return render_template('maintenance_tenant.html', maintenance=tenant_maintenance)
    
    return render_template('maintenance.html', maintenance=MAINTENANCE)

@app.route('/maintenance/request', methods=['GET', 'POST'])
@login_required
def request_maintenance():
    if request.method == 'POST':
        # Handle maintenance request logic
        flash('Maintenance request submitted successfully!', 'success')
        return redirect(url_for('maintenance'))
    
    return render_template('maintenance_form.html')

@app.route('/reports')
@login_required
@role_required('Manager', 'Owner')
def reports():
    return render_template('reports.html', properties=PROPERTIES)

@app.route('/settings')
@login_required
def settings():
    return render_template('settings.html')

@app.route('/profile')
@login_required
def profile():
    return render_template('profile.html')

if __name__ == '__main__':
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    app.run(debug=True, host='0.0.0.0', port=5000)
