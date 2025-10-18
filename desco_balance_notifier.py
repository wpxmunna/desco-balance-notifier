import requests
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


def fetch_data():
    ACCOUNT_NO = os.environ["ACCOUNT_NO"]
    METER_NO = os.environ.get("METER_NO", "")
    URL = "https://prepaid.desco.org.bd/api/tkdes/customer/getBalance"
    params = {
        'accountNo': ACCOUNT_NO,
        'meterNo': METER_NO
    }

    try:
        res = requests.get(url=URL, params=params, verify=False, timeout=30)
        data = res.json()
        inner_data = data.get("data")
        if inner_data is not None:
            balance = inner_data.get("balance")
            return balance
        else:
            return None
    except Exception as err:
        print(f"Error fetching balance: {err}")
        return None


def email_notify(balance):
    """Send email notification using Gmail SMTP"""

    smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
    smtp_port = int(os.getenv("SMTP_PORT", "587"))
    sender_email = os.getenv("SENDER_EMAIL")
    sender_password = os.getenv("SENDER_PASSWORD")
    recipient_email = os.getenv("RECIPIENT_EMAIL", "wpxmunna@gmail.com")

    if not sender_email or not sender_password:
        return False, "Email not configured"

    try:
        # Create message
        message = MIMEMultipart("alternative")
        message["Subject"] = "DESCO Prepaid Balance Update"
        message["From"] = sender_email
        message["To"] = recipient_email

        # Create plain text and HTML versions
        text_content = f"Your current DESCO prepaid balance is: {balance} BDT"

        html_content = f"""
        <html>
          <body style="font-family: Arial, sans-serif;">
            <div style="max-width: 600px; margin: 0 auto; padding: 20px; background-color: #f5f5f5;">
              <h2 style="color: #2c3e50;">DESCO Prepaid Balance Update</h2>
              <div style="background-color: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);">
                <p style="font-size: 16px; color: #34495e;">Your current balance is:</p>
                <p style="font-size: 32px; font-weight: bold; color: #27ae60; margin: 10px 0;">{balance} BDT</p>
                <p style="font-size: 14px; color: #7f8c8d;">Account Number: {os.environ.get('ACCOUNT_NO', 'N/A')}</p>
              </div>
              <hr style="border: none; border-top: 1px solid #ddd; margin: 20px 0;">
              <p style="color: gray; font-size: 12px; text-align: center;">
                This is an automated notification from DESCO Balance Notifier
              </p>
            </div>
          </body>
        </html>
        """

        # Attach both versions
        part1 = MIMEText(text_content, "plain")
        part2 = MIMEText(html_content, "html")
        message.attach(part1)
        message.attach(part2)

        # Send email
        with smtplib.SMTP(smtp_server, smtp_port, timeout=30) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, recipient_email, message.as_string())

        return True, f"Email sent to {recipient_email}"

    except Exception as e:
        return False, f"Email failed: {e}"


def main():
    print("Starting DESCO Balance Notifier...")
    balance = fetch_data()

    if balance is not None:
        print(f"Balance: {balance} BDT")
        success, message = email_notify(balance)
        print(f"Email: {message}")

        if success:
            print("Notification sent successfully!")
        else:
            print("Failed to send notification")
    else:
        print("Failed to fetch balance from DESCO API")


if __name__ == "__main__":
    import warnings
    warnings.filterwarnings('ignore', message='Unverified HTTPS request')
    main()
