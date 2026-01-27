#!/usr/bin/env python3
"""
PropertyPro - Property Management System
Startup Script

This script provides an easy way to start the application with 
proper environment configuration.
"""

import os
import sys
from app import app

def check_dependencies():
    """Check if all required dependencies are installed"""
    try:
        import flask
        print("✓ Flask is installed")
        return True
    except ImportError:
        print("✗ Flask is not installed")
        print("\nPlease install dependencies:")
        print("  pip install -r requirements.txt")
        return False

def main():
    """Main entry point for the application"""
    print("=" * 50)
    print("PropertyPro - Property Management System")
    print("=" * 50)
    print()
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    print("\nStarting application...")
    print(f"Environment: {'Production' if not app.debug else 'Development'}")
    print(f"Host: 0.0.0.0")
    print(f"Port: 5000")
    print()
    print("=" * 50)
    print("Application is running!")
    print("=" * 50)
    print()
    print("Access the application at:")
    print("  → http://localhost:5000")
    print("  → http://127.0.0.1:5000")
    print()
    print("Demo Accounts:")
    print("  Manager : admin@propertypro.com / admin123")
    print("  Owner   : owner@propertypro.com / owner123")
    print("  Tenant  : tenant@propertypro.com / tenant123")
    print()
    print("Press CTRL+C to stop the server")
    print("=" * 50)
    print()
    
    # Start the application
    try:
        app.run(
            host='0.0.0.0',
            port=5000,
            debug=True
        )
    except KeyboardInterrupt:
        print("\n\nShutting down gracefully...")
        print("Thank you for using PropertyPro!")

if __name__ == '__main__':
    main()
