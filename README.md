# PropertyPro - Property Management System

A comprehensive web-based property management system designed for small landlords and agencies in Kenya. Built with Flask and modern web technologies.

## Features

### Core Functionality
- **Property & Unit Management**: Manage multiple properties and their units
- **Tenant Management**: Track tenant information, leases, and documents
- **Automated Billing**: Generate invoices with M-Pesa integration
- **Payment Tracking**: Record and reconcile rent payments with e-receipts
- **Maintenance Management**: Track maintenance requests with SLA monitoring
- **Reporting & Analytics**: Real-time dashboards and financial reports
- **Role-Based Access**: Separate interfaces for Managers, Owners, and Tenants

### Kenya-First Features
- M-Pesa PayBill/Till integration
- KES currency support
- SMS/Email notifications
- Mobile-responsive design

## Technology Stack

### Backend
- **Python 3.8+**
- **Flask 3.0** - Web framework
- **Jinja2** - Template engine

### Frontend
- **HTML5/CSS3** - Structure and styling
- **Bootstrap 5.3** - UI framework
- **Bootstrap Icons** - Icon library
- **Chart.js** - Data visualization
- **Vanilla JavaScript** - Interactivity

### Database (To be integrated)
- **MySQL** - Relational database
- Designed with normalized schema for data integrity

## Project Structure

```
propertypro/
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── static/
│   ├── css/
│   │   └── style.css          # Custom styles
│   ├── js/
│   │   └── main.js            # JavaScript functionality
│   ├── img/                   # Images
│   └── uploads/               # User uploads
└── templates/
    ├── base.html              # Base template
    ├── index.html             # Landing page
    ├── login.html             # Login page
    ├── register.html          # Registration page
    ├── dashboard_manager.html # Manager dashboard
    ├── dashboard_owner.html   # Owner dashboard
    ├── dashboard_tenant.html  # Tenant dashboard
    ├── properties.html        # Properties list
    ├── payments.html          # Payments list
    └── maintenance_form.html  # Maintenance request form
```

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone or Download
```bash
# If you have the project directory
cd propertypro
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
python app.py
```

The application will start on `http://localhost:5000`

## Demo Accounts

The application comes with pre-configured demo accounts:

| Role | Email | Password |
|------|-------|----------|
| Property Manager | admin@propertypro.com | admin123 |
| Property Owner | owner@propertypro.com | owner123 |
| Tenant | tenant@propertypro.com | tenant123 |

## User Roles & Permissions

### Property Manager (Admin)
- Full access to all features
- Manage properties, units, and tenants
- Record payments and generate invoices
- Handle maintenance requests
- Generate reports and analytics
- System configuration

### Property Owner
- View property portfolio performance
- Monitor revenue and occupancy rates
- Access financial reports
- View maintenance requests
- Read-only access to most features

### Tenant
- View payment history
- Make rent payments via M-Pesa
- Submit maintenance requests
- Download receipts
- View lease information

## Key Pages

### Landing Page (`/`)
- Feature showcase
- Registration and login options

### Login (`/login`)
- Secure authentication
- Role-based access control

### Manager Dashboard (`/dashboard`)
- Revenue statistics
- Property overview
- Recent payments
- Active maintenance tickets
- Activity feed

### Owner Dashboard (`/dashboard`)
- Financial overview
- Property performance metrics
- Revenue trends (charts)
- Payment history

### Tenant Portal (`/dashboard`)
- Payment status
- Quick pay functionality
- Maintenance requests
- Document access

### Properties (`/properties`)
- Property grid view
- Occupancy rates
- Quick actions

### Payments (`/payments`)
- Payment records with filters
- Export functionality
- M-Pesa code tracking
- Receipt generation

### Maintenance (`/maintenance`)
- Request form with image upload
- Ticket tracking
- Status updates
- SLA monitoring

## Features Implementation

### Current (Frontend)
- ✅ Responsive design for all devices
- ✅ Modern, professional UI
- ✅ Role-based navigation
- ✅ Interactive dashboards
- ✅ Form validation
- ✅ Data tables with sorting
- ✅ Modal dialogs
- ✅ Alert notifications

### To Be Implemented (Backend)
- ⏳ MySQL database integration
- ⏳ M-Pesa API integration
- ⏳ SMS/Email notifications
- ⏳ PDF receipt generation
- ⏳ CSV export functionality
- ⏳ Image upload processing
- ⏳ Authentication & authorization
- ⏳ Data validation & sanitization

## Database Schema (Planned)

Key tables:
- `users` - User accounts
- `properties` - Property details
- `units` - Individual rental units
- `tenants` - Tenant information
- `leases` - Lease agreements
- `payments` - Payment records
- `maintenance` - Maintenance requests

## Customization

### Styling
Edit `/static/css/style.css` to customize colors, fonts, and layout.

### Branding
Update the following in `base.html`:
- Logo/Brand name
- Color scheme (CSS variables)
- Footer text

### Features
Modify routes in `app.py` to add/remove functionality.

## Security Considerations

### Implemented
- Password hashing (bcrypt) - planned
- Session management
- CSRF protection - planned
- Input validation - planned
- Role-based access control

### Recommended for Production
- HTTPS/SSL certificates
- Environment variables for secrets
- Database connection pooling
- Rate limiting
- Backup strategies
- Audit logging

## Deployment

### Development
```bash
python app.py
```

### Production (Example with Gunicorn)
```bash
# Install Gunicorn
pip install gunicorn

# Run with Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Environment Variables (Production)
```bash
export FLASK_ENV=production
export SECRET_KEY=your-secret-key-here
export DATABASE_URL=your-database-url
```

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## Performance

- Optimized asset loading
- Lazy loading for images
- Minimal JavaScript dependencies
- Efficient CSS with Bootstrap
- Chart.js for fast visualizations

## Contributing

This is an academic project developed by:
- **Name**: Matheka Kimeu
- **Reg No**: 22/04091
- **Course**: BSc. Information Communication Technology
- **Institution**: KCA University
- **Supervisor**: Ezekiel Kuria

## License

This project is developed for academic purposes.

## Support

For issues or questions:
- Review the documentation
- Check the demo accounts
- Examine the code comments

## Acknowledgments

- KCA University School of Technology
- Supervisor: Ezekiel Kuria
- Bootstrap team for the excellent UI framework
- Flask community for the robust web framework

## Version History

### v1.0.0 (January 2026)
- Initial release with frontend implementation
- Role-based dashboards
- Property and payment management UI
- Maintenance request system
- Responsive design

## Roadmap

### Phase 1 (Current)
- ✅ Frontend implementation
- ✅ Template structure
- ✅ Responsive design

### Phase 2 (Next)
- Database integration
- Backend logic implementation
- Authentication system
- M-Pesa integration

### Phase 3 (Future)
- SMS/Email notifications
- Advanced reporting
- Mobile app
- API development

---

**Built with ❤️ for PropertyPro**
