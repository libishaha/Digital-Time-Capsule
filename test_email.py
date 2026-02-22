from dotenv import load_dotenv
load_dotenv()

from app.email_service import send_confirmation_email

send_confirmation_email("libisha01@gmail.com", "February 22, 2031")
print("Email sent successfully!")