# DESCO Balance Notifier

Automated email notifications for your DESCO prepaid electricity balance.

## Features

- ✅ Automatic balance checking twice daily (11:59 AM & 11:59 PM)
- ✅ Email notifications with beautiful HTML formatting
- ✅ Runs on GitHub Actions (completely free)
- ✅ No maintenance required
- ✅ Secure credential storage

## Quick Start

### 1. Create GitHub Repository
- Go to https://github.com/new
- Name: `desco-balance-notifier`
- Click "Create repository"

### 2. Upload Files
Upload these files to your repository:
- `desco_balance_notifier.py`
- `.github/workflows/desco_notifier.yml`

### 3. Configure Secrets
Go to **Settings** → **Secrets and variables** → **Actions**

Add these secrets:
- `ACCOUNT_NO` - Your DESCO account number
- `METER_NO` - Leave empty
- `SENDER_EMAIL` - Gmail address for sending
- `SENDER_PASSWORD` - Gmail app password
- `RECIPIENT_EMAIL` - Email to receive notifications
- `SMTP_SERVER` - `smtp.gmail.com`
- `SMTP_PORT` - `587`

### 4. Test
- Go to **Actions** tab
- Run workflow manually
- Check your email!

## Schedule

The script runs automatically at:
- 11:59 AM Bangladesh Time (05:59 UTC)
- 11:59 PM Bangladesh Time (17:59 UTC)

## Requirements

- Python 3.11+
- requests
- python-dotenv (for local testing)

## Local Testing

1. Create `.env` file with your credentials
2. Install dependencies: `pip install requests python-dotenv`
3. Run: `python desco_balance_notifier.py`

## Documentation

See `SETUP_INSTRUCTIONS.md` for detailed setup guide.

## License

Free to use and modify.
