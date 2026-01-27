# PropertyPro - Developer Documentation

## Project Overview

PropertyPro is a comprehensive property management system built with Flask and modern web technologies. This document provides detailed information for developers working on or extending the system.

## Architecture

### Backend (Flask)
- **Framework**: Flask 3.0
- **Template Engine**: Jinja2
- **Session Management**: Flask sessions with secure cookies
- **Routing**: RESTful URL patterns

### Frontend
- **UI Framework**: Bootstrap 5.3
- **Icons**: Bootstrap Icons
- **Charts**: Chart.js 4.4
- **JavaScript**: Vanilla JS (ES6+)

### Design Patterns
- **MVC Pattern**: Model-View-Controller architecture
- **Template Inheritance**: Base template with child templates
- **Role-Based Access Control**: Decorator-based authorization
- **RESTful Routes**: Semantic URL structure

## Directory Structure

```
propertypro/
├── app.py                      # Main application file
├── run.py                      # Startup script
├── requirements.txt            # Python dependencies
├── README.md                   # User documentation
├── DOCUMENTATION.md            # This file
│
├── static/                     # Static assets
│   ├── css/
│   │   └── style.css          # Custom styles
│   ├── js/
│   │   └── main.js            # JavaScript functionality
│   ├── img/                   # Images
│   └── uploads/               # User uploads
│
└── templates/                  # Jinja2 templates
    ├── base.html              # Base template
    ├── index.html             # Landing page
    ├── login.html             # Authentication
    ├── register.html          # User registration
    ├── dashboard_*.html       # Role-specific dashboards
    ├── properties.html        # Property management
    ├── units.html             # Unit management
    ├── tenants.html           # Tenant management
    ├── payments.html          # Payment tracking
    ├── maintenance*.html      # Maintenance system
    ├── reports.html           # Reporting
    ├── settings.html          # Configuration
    └── profile.html           # User profile
```

## Key Components

### 1. Authentication System

#### Login Flow
```python
@app.route('/login', methods=['GET', 'POST'])
def login():
    # Verify credentials
    # Create session
    # Redirect to dashboard
```

#### Session Management
```python
session['user'] = email
session['role'] = role
session['name'] = name
```

#### Access Control Decorators
```python
@login_required
def protected_route():
    pass

@role_required('Manager', 'Owner')
def admin_only():
    pass
```

### 2. Template System

#### Base Template (base.html)
- Navigation bar (role-aware)
- Flash message display
- Footer
- Common CSS/JS includes
- Block definitions for content

#### Template Inheritance
```jinja2
{% extends "base.html" %}
{% block title %}Page Title{% endblock %}
{% block content %}
    <!-- Page content -->
{% endblock %}
```

#### Jinja2 Features Used
- Template inheritance (`extends`)
- Block definitions (`block`)
- Control structures (`if`, `for`)
- Variable output (`{{ }}`)
- Filters (`format`, `sum`)
- Tests (`equalto`)

### 3. Role-Based Views

#### Manager Dashboard
- Full system access
- Property/unit/tenant management
- Payment recording
- Maintenance assignment
- Report generation

#### Owner Dashboard
- Portfolio overview
- Financial metrics
- Property performance
- Payment history (read-only)

#### Tenant Portal
- Payment status
- Payment submission
- Maintenance requests
- Document access

### 4. Data Flow

#### Mock Data Structure
```python
PROPERTIES = [
    {
        'id': 1,
        'name': 'Property Name',
        'location': 'Location',
        'total_units': 20,
        'occupied': 18
    }
]
```

#### Future Database Integration
- MySQL with SQLAlchemy ORM
- Relationship mapping
- Migration management
- Query optimization

### 5. Frontend Components

#### Bootstrap Components
- Cards
- Tables
- Forms
- Modals
- Alerts
- Badges
- Progress bars
- Dropdowns

#### Custom Components
- Statistics cards with icons
- Activity feeds
- Property cards
- Tenant cards
- Report cards

#### JavaScript Functionality
- Auto-hide alerts
- Form validation
- Search/filter
- Table sorting
- Phone number formatting
- Currency formatting
- Copy to clipboard
- Image preview
- Print functionality
- CSV export

## Styling System

### CSS Architecture

#### Variables
```css
:root {
    --primary-color: #667eea;
    --secondary-color: #764ba2;
    --success-color: #10b981;
    /* ... */
}
```

#### Component Styles
- Cards with hover effects
- Gradient buttons
- Custom badges
- Progress bars
- Activity feeds
- Form enhancements

#### Responsive Design
- Mobile-first approach
- Breakpoints at 768px and 1024px
- Flexible grids
- Responsive tables

## JavaScript Organization

### Event Listeners
```javascript
document.addEventListener('DOMContentLoaded', function() {
    // Initialize components
});
```

### Key Functions
- `showLoading()` / `hideLoading()`
- Alert auto-dismiss
- Form validation
- Data formatting
- Table operations
- Modal handling

## Adding New Features

### Step 1: Create Route
```python
@app.route('/new-feature')
@login_required
@role_required('Manager')
def new_feature():
    # Logic here
    return render_template('new_feature.html', data=data)
```

### Step 2: Create Template
```html
{% extends "base.html" %}
{% block title %}New Feature{% endblock %}
{% block content %}
    <!-- Content here -->
{% endblock %}
```

### Step 3: Add Navigation Link
```html
<li class="nav-item">
    <a class="nav-link" href="{{ url_for('new_feature') }}">
        <i class="bi bi-icon"></i> New Feature
    </a>
</li>
```

### Step 4: Add Styling (if needed)
```css
.new-feature-class {
    /* Styles */
}
```

### Step 5: Add JavaScript (if needed)
```javascript
// Event handlers
// API calls
// DOM manipulation
```

## Database Integration Guide

### 1. Install SQLAlchemy
```bash
pip install Flask-SQLAlchemy
pip install pymysql
```

### 2. Configure Database
```python
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://user:pass@localhost/db'
db = SQLAlchemy(app)
```

### 3. Define Models
```python
class Property(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    # ...
```

### 4. Create Tables
```python
with app.app_context():
    db.create_all()
```

### 5. Replace Mock Data
```python
# Old
properties = PROPERTIES

# New
properties = Property.query.all()
```

## API Integration

### M-Pesa Integration
```python
import requests

def initiate_stk_push(phone, amount):
    # API call to M-Pesa
    response = requests.post(url, json=payload, headers=headers)
    return response.json()
```

### SMS Notifications
```python
def send_sms(phone, message):
    # API call to SMS gateway
    pass
```

### Email Notifications
```python
from flask_mail import Mail, Message

def send_email(to, subject, body):
    msg = Message(subject, recipients=[to])
    msg.body = body
    mail.send(msg)
```

## Security Best Practices

### 1. Password Hashing
```python
from werkzeug.security import generate_password_hash, check_password_hash

hashed = generate_password_hash(password)
check_password_hash(hashed, password)
```

### 2. CSRF Protection
```python
from flask_wtf.csrf import CSRFProtect
csrf = CSRFProtect(app)
```

### 3. Input Validation
```python
from wtforms import StringField, validators

class LoginForm(FlaskForm):
    email = StringField('Email', [validators.Email()])
```

### 4. SQL Injection Prevention
```python
# Use parameterized queries
user = User.query.filter_by(email=email).first()
```

### 5. XSS Prevention
```html
<!-- Jinja2 auto-escapes -->
{{ user_input }}
```

## Testing

### Unit Tests
```python
import unittest

class TestRoutes(unittest.TestCase):
    def test_login_page(self):
        response = self.client.get('/login')
        self.assertEqual(response.status_code, 200)
```

### Integration Tests
```python
def test_login_flow(self):
    # Test complete login workflow
    pass
```

## Deployment Checklist

### Development
- [x] Set DEBUG=True
- [x] Use Flask development server
- [x] Mock data for testing

### Production
- [ ] Set DEBUG=False
- [ ] Use production WSGI server (Gunicorn)
- [ ] Configure environment variables
- [ ] Set up database with real data
- [ ] Enable HTTPS
- [ ] Configure logging
- [ ] Set up monitoring
- [ ] Implement backup strategy
- [ ] Configure firewall
- [ ] Set up domain and DNS

## Environment Variables

```bash
# Required
export SECRET_KEY="your-secret-key"
export DATABASE_URL="mysql://user:pass@host/db"

# Optional
export MAIL_SERVER="smtp.gmail.com"
export MAIL_PORT=587
export MAIL_USERNAME="your@email.com"
export MAIL_PASSWORD="password"
export MPESA_CONSUMER_KEY="key"
export MPESA_CONSUMER_SECRET="secret"
export SMS_API_KEY="key"
```

## Performance Optimization

### 1. Caching
```python
from flask_caching import Cache
cache = Cache(app, config={'CACHE_TYPE': 'simple'})

@cache.cached(timeout=300)
def expensive_operation():
    pass
```

### 2. Database Query Optimization
- Use eager loading
- Implement pagination
- Add indexes
- Optimize N+1 queries

### 3. Asset Optimization
- Minify CSS/JS
- Compress images
- Enable gzip
- Use CDN for libraries

## Troubleshooting

### Common Issues

#### 1. Template Not Found
```
TemplateNotFound: template.html
```
**Solution**: Check template name and location

#### 2. Static Files Not Loading
**Solution**: Run `flask --reload` or check static folder

#### 3. Session Not Persisting
**Solution**: Set `SECRET_KEY` properly

#### 4. Database Connection Error
**Solution**: Verify DATABASE_URL and credentials

## Contributing Guidelines

1. Fork the repository
2. Create a feature branch
3. Write clean, documented code
4. Test thoroughly
5. Submit pull request

## Code Style

### Python (PEP 8)
- 4 spaces for indentation
- Max line length: 79 characters
- Descriptive variable names
- Docstrings for functions

### HTML/CSS
- 2 spaces for indentation
- Semantic HTML
- BEM naming for CSS classes

### JavaScript
- 2 spaces for indentation
- ES6+ syntax
- JSDoc comments

## Resources

### Documentation
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Jinja2 Documentation](https://jinja.palletsprojects.com/)
- [Bootstrap Documentation](https://getbootstrap.com/)
- [Chart.js Documentation](https://www.chartjs.org/)

### Tools
- VSCode with Python extension
- Chrome DevTools
- Postman for API testing

## Support

For questions or issues:
1. Check this documentation
2. Review code comments
3. Examine example implementations
4. Contact project maintainer

---

**Last Updated**: January 2026
**Version**: 1.0.0
**Author**: Matheka Kimeu
