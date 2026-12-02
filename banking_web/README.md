# FORTIS – Banking Management System

A web-based Banking Management System built using Django and MySQL. FORTIS provides a simple interface to manage customers, bank accounts, deposits, withdrawals, and fund transfers.

## Features

- Secure login and logout
- Dashboard with banking statistics
- Customer management
- Account management
- Transaction history
- Deposit and withdrawal operations
- Fund transfers between accounts
- MySQL database integration
- Environment-based configuration for sensitive credentials

## Technology Stack

- **Backend:** Python, Django
- **Database:** MySQL
- **Frontend:** HTML, CSS
- **Database Connectivity:** mysqlclient
- **Environment Management:** python-dotenv

## Project Structure

```text
banking_web/
├── banking/
├── config/
├── templates/
├── static/
├── .env.example
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/richardraj047/banking-management-system.git
```

### 2. Navigate to the Django project

```bash
cd banking-management-system/banking_web
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file by copying `.env.example` and enter your own Django secret key and MySQL credentials.

### 6. Configure MySQL

Create or import the `banking_management_system` database and its required tables and stored procedures using the SQL scripts in the repository.

### 7. Run the application

```bash
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

## Security Note

This project is intended for learning and demonstration purposes. Use dummy data only. Never commit your `.env` file, passwords, or secret keys to GitHub.

## Author

Developed as a Python Django and MySQL Banking Management System project.