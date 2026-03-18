"""
Database configuration for DEMS ML project
Loads credentials from environment variables for security
"""
import os

# Try to load dotenv, but don't fail if it's not installed
try:
    from dotenv import load_dotenv
    # Load environment variables from .env file
    load_dotenv()
except ImportError:
    # If python-dotenv is not installed, just use environment variables
    pass

# Database configuration from environment variables
# Defaults are provided but should be overridden via .env file or environment variables
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', ''),
    'database': os.getenv('DB_NAME', 'dems_db'),
    'charset': 'utf8mb4'
}

# Validate that credentials are set (warn if using defaults)
if DB_CONFIG['password'] == '' or DB_CONFIG['user'] == 'root':
    import warnings
    warnings.warn(
        "Using default database credentials. Please set up a .env file with your actual credentials. "
        "See SETUP.md for instructions.",
        UserWarning
    )

