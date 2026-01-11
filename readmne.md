# Supply Chain Blockchain Tracker

A Flask-based blockchain application for tracking products through the supply chain.

## Features
- User registration and authentication
- Role-based access (Manufacturer, Distributor, Retailer, Admin)
- Blockchain-based supply chain tracking
- SQLite database for persistence
- Real-time blockchain validation
- Beautiful modern UI

## Fixed Issues
1. ✅ Added missing HTML templates (register.html, login.html, index.html)
2. ✅ Fixed login error handling with proper error messages
3. ✅ Added session authentication checks
4. ✅ Improved UI with responsive design
5. ✅ Added proper database initialization
6. ✅ Fixed blockchain validation

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install Flask Werkzeug
```

### Step 2: Run the Application
```bash
python app.py
```

The application will start on `http://127.0.0.1:5000` or `http://localhost:5000`

## How to Use

### 1. Register a New User
- Navigate to `http://localhost:5000/register`
- Enter username, password, and select a role
- Click "Register"

### 2. Login
- Navigate to `http://localhost:5000/login`
- Enter your username and password
- Click "Login"

### 3. Add Supply Chain Updates
- Fill in the Product ID, Location, and Status
- Click "Add to Blockchain"
- The update will be added as a new block

### 4. View Blockchain
- Click "Load Blockchain" to see all blocks
- Click "Validate Chain" to verify blockchain integrity

### 5. Logout
- Click the "Logout" button in the header

## Application Structure
```
blockchain_app/
├── app.py                 # Main Flask application
├── blockchain.py          # Blockchain logic
├── database.db           # SQLite database (auto-created)
├── requirements.txt      # Python dependencies
├── templates/
│   ├── register.html     # Registration page
│   ├── login.html        # Login page
│   └── index.html        # Main dashboard
└── README.md            # This file
```

## Default Test Account (Optional)
You can create a test account by registering through the UI:
- Username: admin
- Password: admin123
- Role: Admin

## Database Schema

### Users Table
- user_id (PRIMARY KEY)
- username (UNIQUE)
- password (hashed)
- role

### Blocks Table
- block_index (PRIMARY KEY)
- product_id
- location
- status
- timestamp
- previous_hash
- updated_by
- hash

## Troubleshooting

### Issue: "Invalid credentials"
**Solution**: Make sure you've registered an account first at `/register`

### Issue: Templates not found
**Solution**: Ensure the `templates/` folder exists with all three HTML files

### Issue: Database errors
**Solution**: Delete `database.db` and restart the app to recreate the database

### Issue: Port already in use
**Solution**: Change the port in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Use a different port
```

## Security Notes
- In production, change the `secret_key` in `app.py` to a strong random value
- Use HTTPS in production
- Store passwords securely (already using Werkzeug's password hashing)
- Add rate limiting for login attempts
- Use environment variables for sensitive configuration

## License
MIT License