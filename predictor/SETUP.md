# Database Configuration Setup

## Security Notice
Database credentials are now stored in environment variables to keep them secure and out of version control.

## Setup Instructions

1. **Create a `.env` file** in the `predictor` directory with the following format:

```env
DB_HOST=srv1322.hstgr.io
DB_USER=your_username_here
DB_PASSWORD=your_password_here
DB_NAME=your_database_name_here
```

2. **Replace the placeholder values** with your actual database credentials.

3. **Install the required package** (if not already installed):
```bash
pip install python-dotenv
```

4. **Verify `.env` is in `.gitignore`** - The `.env` file should never be committed to version control.

## How It Works

- The `config.py` file automatically loads credentials from the `.env` file
- If `.env` doesn't exist, it falls back to environment variables or default values
- All Python scripts import `DB_CONFIG` from `config.py` instead of hardcoding credentials

## Security Best Practices

✅ **DO:**
- Keep `.env` file local only
- Add `.env` to `.gitignore`
- Use environment variables in production
- Share `.env.example` as a template (without real credentials)

❌ **DON'T:**
- Commit `.env` to version control
- Share credentials in code or documentation
- Use the same credentials across environments

