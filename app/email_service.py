import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv

load_dotenv()

SMTP_HOST     = os.environ.get('SMTP_HOST', 'smtp.gmail.com')
SMTP_PORT     = int(os.environ.get('SMTP_PORT', 587))
SMTP_USER     = os.environ.get('SMTP_USER')
SMTP_PASSWORD = os.environ.get('SMTP_PASSWORD')
APP_URL       = os.environ.get('APP_URL', 'http://127.0.0.1:5000')


def _send(to_email, subject, html_body):
    """Core send function — reused by both emails below."""
    msg = MIMEMultipart('alternative')
    msg['Subject'] = subject
    msg['From']    = f"TimeCapsule ✉ <{SMTP_USER}>"
    msg['To']      = to_email
    msg.attach(MIMEText(html_body, 'html'))

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.ehlo()
        server.starttls()
        server.login(SMTP_USER, SMTP_PASSWORD)
        server.sendmail(SMTP_USER, to_email, msg.as_string())


def send_confirmation_email(to_email, open_date_str):
    """Sent immediately after the capsule is locked."""
    subject = "⏳ Your Time Capsule Has Been Sealed"
    html = f"""
    <div style="background:#0a1628;padding:40px 0;font-family:Georgia,serif;">
      <div style="max-width:520px;margin:0 auto;background:#0f1e35;border-radius:12px;
                  overflow:hidden;box-shadow:0 8px 32px rgba(0,0,0,0.5);">

        <!-- Header -->
        <div style="background:linear-gradient(135deg,#1a2a4a,#0a1628);
                    padding:36px 32px;text-align:center;
                    border-bottom:1px solid rgba(245,200,66,0.2);">
          <div style="font-size:48px;margin-bottom:8px;">⏳</div>
          <h1 style="color:#F5C842;font-size:26px;margin:0;letter-spacing:1px;">
            TimeCapsule
          </h1>
          <p style="color:rgba(240,237,230,0.5);font-size:13px;
                    letter-spacing:3px;margin:6px 0 0;text-transform:uppercase;">
            sealed &amp; safe
          </p>
        </div>

        <!-- Body -->
        <div style="padding:32px;">
          <p style="color:#F0EDE6;font-size:17px;line-height:1.7;margin:0 0 20px;">
            Your capsule has been locked under the stars. 🌙
          </p>
          <p style="color:rgba(240,237,230,0.7);font-size:15px;line-height:1.7;margin:0 0 24px;">
            We'll keep your letter and memories safely sealed until
            <strong style="color:#F5C842;">{open_date_str}</strong>.
            On that day, we'll send you a link to open your capsule.
          </p>

          <div style="background:rgba(245,200,66,0.07);border:1px solid rgba(245,200,66,0.2);
                      border-radius:8px;padding:16px 20px;margin-bottom:24px;">
            <p style="color:rgba(240,237,230,0.5);font-size:12px;
                      letter-spacing:2px;text-transform:uppercase;margin:0 0 6px;">
              Opens on
            </p>
            <p style="color:#F5C842;font-size:18px;margin:0;font-weight:bold;">
              {open_date_str}
            </p>
          </div>

          <p style="color:rgba(240,237,230,0.4);font-size:12px;line-height:1.6;margin:0;">
            Keep this email safe. If you lose access to your inbox,
            your capsule will still be waiting for you.
          </p>
        </div>

        <!-- Footer -->
        <div style="padding:16px 32px;border-top:1px solid rgba(255,255,255,0.05);
                    text-align:center;">
          <p style="color:rgba(240,237,230,0.25);font-size:11px;margin:0;">
            TimeCapsule · seal your memories under the stars
          </p>
        </div>

      </div>
    </div>
    """
    _send(to_email, subject, html)


def send_unlock_email(to_email, token, open_date_str):
    """Sent on the open date — contains the secure link."""
    open_link = f"{APP_URL}/open/{token}"
    subject   = "🔓 Your Time Capsule Is Ready to Open"
    html = f"""
    <div style="background:#0a1628;padding:40px 0;font-family:Georgia,serif;">
      <div style="max-width:520px;margin:0 auto;background:#0f1e35;border-radius:12px;
                  overflow:hidden;box-shadow:0 8px 32px rgba(0,0,0,0.5);">

        <!-- Header -->
        <div style="background:linear-gradient(135deg,#1a2a4a,#0a1628);
                    padding:36px 32px;text-align:center;
                    border-bottom:1px solid rgba(245,200,66,0.2);">
          <div style="font-size:48px;margin-bottom:8px;">🔓</div>
          <h1 style="color:#F5C842;font-size:26px;margin:0;letter-spacing:1px;">
            The moment has arrived
          </h1>
          <p style="color:rgba(240,237,230,0.5);font-size:13px;
                    letter-spacing:3px;margin:6px 0 0;text-transform:uppercase;">
            {open_date_str}
          </p>
        </div>

        <!-- Body -->
        <div style="padding:32px;">
          <p style="color:#F0EDE6;font-size:17px;line-height:1.7;margin:0 0 20px;">
            The day has come. Your past self wrote you a letter —
            and it has been waiting patiently, sealed under the stars.
          </p>
          <p style="color:rgba(240,237,230,0.7);font-size:15px;line-height:1.7;margin:0 0 28px;">
            Click below to open your capsule and read what you wrote.
          </p>

          <!-- CTA Button -->
          <div style="text-align:center;margin-bottom:28px;">
            <a href="{open_link}"
               style="display:inline-block;padding:16px 48px;
                      background:linear-gradient(135deg,#F5C842,#D4A017);
                      color:#1a0a00;font-size:17px;font-weight:bold;
                      text-decoration:none;border-radius:50px;
                      box-shadow:0 4px 20px rgba(245,200,66,0.4);
                      letter-spacing:1px;">
              Open My Capsule ✉
            </a>
          </div>

          <p style="color:rgba(240,237,230,0.35);font-size:12px;
                    line-height:1.6;text-align:center;margin:0;">
            Or paste this link in your browser:<br>
            <span style="color:rgba(245,200,66,0.5);word-break:break-all;">
              {open_link}
            </span>
          </p>
        </div>

        <div style="padding:16px 32px;border-top:1px solid rgba(255,255,255,0.05);
                    text-align:center;">
          <p style="color:rgba(240,237,230,0.25);font-size:11px;margin:0;">
            TimeCapsule · seal your memories under the stars
          </p>
        </div>

      </div>
    </div>
    """
    _send(to_email, subject, html)