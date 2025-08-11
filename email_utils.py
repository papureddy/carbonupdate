import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

def send_confirmation_email(to_email, donor_name, amount):
    sender = "your_email@gmail.com"
    password = "your_app_password"
    message = MIMEMultipart("alternative")
    message["From"] = sender
    message["To"] = to_email
    message["Subject"] = "Thank You for Your Donation! 🌱"

    html_content = f"""
    <html>
      <body style="font-family: Arial; background: #f9f9f9; padding: 20px;">
        <div style="max-width: 600px; margin: auto; background: white; padding: 25px; border-radius: 10px;">
          <h2 style="color: #4caf50;">Thank You, {donor_name}!</h2>
          <p>We’ve received your donation of <strong>₹{amount}</strong>. Your support helps plant trees and protect the environment.</p>
          <p style="margin-top: 30px; color: #888; font-size: 0.9em;">
            With gratitude,<br>The Tree Donation Team
          </p>
        </div>
      </body>
    </html>
    """

    message.attach(MIMEText(html_content, "html"))
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender, password)
        server.sendmail(sender, to_email, message.as_string())
        server.quit()
        return True
    except Exception as e:
        print("Email error:", e)
        return False

