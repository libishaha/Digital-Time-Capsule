from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime
import atexit


def send_due_capsules(app):
    """Check DB for capsules due today and send unlock emails."""
    from app.email_service import send_unlock_email
    from app import mysql

    with app.app_context():
        try:
            cursor = mysql.connection.cursor()
            today  = datetime.today().strftime('%Y-%m-%d')

            # Find all capsules whose open_date is today or past, not yet opened
            cursor.execute("""
                SELECT token, email, open_date
                FROM capsules
                WHERE open_date <= %s AND is_opened = FALSE
            """, (today,))

            due_capsules = cursor.fetchall()
            cursor.close()

            print(f"[Scheduler] {datetime.now().strftime('%Y-%m-%d %H:%M')} — checking capsules. Found {len(due_capsules)} due.")

            for token, email, open_date in due_capsules:
                try:
                    open_date_str = open_date.strftime('%B %d, %Y') if hasattr(open_date, 'strftime') else str(open_date)
                    send_unlock_email(email, token, open_date_str)
                    print(f"[Scheduler] Unlock email sent to {email}")
                except Exception as e:
                    print(f"[Scheduler] Failed to send to {email}: {e}")

        except Exception as e:
            print(f"[Scheduler] DB error: {e}")


def start_scheduler(app):
    scheduler = BackgroundScheduler()

    # Run every day at 8:00 AM
    scheduler.add_job(
        func=lambda: send_due_capsules(app),
        trigger='cron',
        hour=8,
        minute=0,
        id='daily_capsule_check'
    )

    scheduler.start()
    print("[Scheduler] Started — will check capsules daily at 8:00 AM")

    # Shut down cleanly when app exits
    atexit.register(lambda: scheduler.shutdown())