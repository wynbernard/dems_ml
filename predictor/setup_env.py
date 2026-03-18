"""
Helper script to create .env file for database configuration
Run this script to set up your database credentials securely
"""
import os

def create_env_file():
    """Create .env file with database credentials"""
    env_path = os.path.join(os.path.dirname(__file__), '.env')
    
    if os.path.exists(env_path):
        response = input(".env file already exists. Overwrite? (y/n): ")
        if response.lower() != 'y':
            print("Cancelled. Existing .env file preserved.")
            return
    
    print("\n=== Database Configuration Setup ===")
    print("Enter your database credentials (press Enter to use defaults):\n")
    
    host = input("DB_HOST [srv1322.hstgr.io]: ").strip() or "srv1322.hstgr.io"
    user = input("DB_USER [u520834156_userDEMS]: ").strip() or "u520834156_userDEMS"
    password = input("DB_PASSWORD: ").strip()
    database = input("DB_NAME [u520834156_DBDems]: ").strip() or "u520834156_DBDems"
    
    if not password:
        print("\n⚠️  Warning: No password provided. You may need to set it manually in .env file.")
    
    env_content = f"""# Database Configuration
# This file contains sensitive credentials - DO NOT COMMIT TO VERSION CONTROL

DB_HOST={host}
DB_USER={user}
DB_PASSWORD={password}
DB_NAME={database}
"""
    
    try:
        with open(env_path, 'w') as f:
            f.write(env_content)
        print(f"\n✅ .env file created successfully at: {env_path}")
        print("⚠️  Remember: Never commit this file to version control!")
    except Exception as e:
        print(f"\n❌ Error creating .env file: {e}")

if __name__ == "__main__":
    create_env_file()

