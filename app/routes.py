from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import mysql
from app.models import save_capsule, get_capsule_by_token, mark_capsule_opened
from app.utils import generate_token
from app.email_service import send_confirmation_email
import os
from werkzeug.utils import secure_filename
from datetime import datetime
from flask import send_from_directory


main = Blueprint('main', __name__)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


# ── Home ──
@main.route('/')
def home():
    return render_template('home.html')


# ── Create page ──
@main.route('/create')
def create():
    return render_template('create.html')


# ── Submit capsule ──
@main.route('/submit', methods=['POST'])
def submit():
    letter    = request.form.get('letter', '').strip()
    open_date = request.form.get('open_date', '').strip()
    email     = request.form.get('email', '').strip()
    image_file = request.files.get('image')

    # Basic validation
    if not letter or not open_date or not email:
        return render_template('create.html', error="Please fill in all required fields.")

    # Validate open_date is in the future
    try:
        open_dt = datetime.strptime(open_date, '%Y-%m-%d').date()
        if open_dt <= datetime.today().date():
            return render_template('create.html', error="Open date must be in the future.")
    except ValueError:
        return render_template('create.html', error="Invalid date format.")

    # Handle image upload
    image_filename = None
    if image_file and image_file.filename != '' and allowed_file(image_file.filename):
        filename = secure_filename(image_file.filename)
        # Make unique by prepending timestamp
        unique_name = f"{int(datetime.now().timestamp())}_{filename}"
        upload_folder = os.path.join(os.path.dirname(__file__), 'uploads')
        os.makedirs(upload_folder, exist_ok=True)
        image_file.save(os.path.join(upload_folder, unique_name))
        image_filename = unique_name

    # Generate secure token
    token = generate_token()

    # Save to database
    save_capsule(
        capsule_type='memory_box',
        letter=letter,
        image_filename=image_filename,
        open_date=open_date,
        email=email,
        token=token
    )

    # Send confirmation email
    try:
        open_dt_str = open_dt.strftime('%B %d, %Y')
        send_confirmation_email(email, open_dt_str)
    except Exception as e:
        print(f"[Email Error] Confirmation email failed: {e}")
        # Don't crash the app if email fails — capsule is still saved

    return redirect(url_for('main.success', token=token))


# ── Success page ──
@main.route('/success/<token>')
def success(token):
    return render_template('success.html', token=token)


# ── Open capsule ──
@main.route('/open/<token>')
def open_capsule(token):
    capsule = get_capsule_by_token(token)

    if not capsule:
        return render_template('error.html', message="Capsule not found. Please check your link."), 404

    # capsule columns: id, capsule_type, letter, image_filename, open_date, email, token, is_opened, created_at
    open_date = capsule[4]   # date object or string from DB
    today     = datetime.today().date()

    # Convert if needed
    if isinstance(open_date, str):
        open_date = datetime.strptime(open_date, '%Y-%m-%d').date()

    if today < open_date:
        days_left = (open_date - today).days
        return render_template('not_yet.html', open_date=open_date, days_left=days_left)

    # Mark as opened
    mark_capsule_opened(token)

    return render_template('open_capsule.html', capsule=capsule)


@main.route('/uploads/<filename>')
def uploaded_file(filename):
    upload_folder = os.path.join(os.path.dirname(__file__), 'uploads')
    return send_from_directory(upload_folder, filename)