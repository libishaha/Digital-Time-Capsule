# ⏳ Digital Time Capsule

> *Seal your memories under the stars.*

A full-stack web app where users write letters to their future selves,
lock them with a date, and receive them via email when the moment arrives.

## ✨ Features

- 🌙 Beautiful night sky UI with animated stars and moon
- 🪵 Wooden sidebar multi-step capsule creation form
- ✉ Vintage paper letter writing experience
- 🖼 Optional image upload
- 📅 Choose 5 years, 10 years, or a custom date
- 🔒 Secure token-based capsule locking
- 📬 Confirmation email on lock
- ⏰ Daily scheduler — sends unlock email on the open date
- 🔓 Beautiful capsule reveal page

## 🛠 Tech Stack

- **Backend:** Python, Flask, MySQL
- **Frontend:** HTML, CSS, Vanilla JavaScript
- **Email:** SMTP via Gmail App Password
- **Scheduler:** APScheduler

## 🚀 Setup Instructions

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/digital-time-capsule.git
cd digital-time-capsule
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate # Mac/Linux
pip install -r requirements.txt
```

### 3. Create `.env` file
```
SECRET_KEY=your-secret-key
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your_mysql_password
MYSQL_DB=time_capsule_db
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your_gmail@gmail.com
SMTP_PASSWORD=your_app_password
APP_URL=http://127.0.0.1:5000
```

### 4. Set up MySQL
```sql
CREATE DATABASE time_capsule_db;
USE time_capsule_db;

CREATE TABLE capsules (
    id INT AUTO_INCREMENT PRIMARY KEY,
    capsule_type VARCHAR(50) NOT NULL,
    letter TEXT NOT NULL,
    image_filename VARCHAR(255),
    open_date DATE NOT NULL,
    email VARCHAR(255) NOT NULL,
    token VARCHAR(100) NOT NULL UNIQUE,
    is_opened BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### 5. Run
```bash
python run.py
```

Visit `http://127.0.0.1:5000`
