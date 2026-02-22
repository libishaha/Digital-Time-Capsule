from app import mysql

def save_capsule(capsule_type, letter, image_filename, open_date, email, token):
    cursor = mysql.connection.cursor()
    cursor.execute("""
        INSERT INTO capsules 
        (capsule_type, letter, image_filename, open_date, email, token)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (capsule_type, letter, image_filename, open_date, email, token))
    mysql.connection.commit()
    cursor.close()

def get_capsule_by_token(token):
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM capsules WHERE token = %s", (token,))
    capsule = cursor.fetchone()
    cursor.close()
    return capsule

def mark_capsule_opened(token):
    cursor = mysql.connection.cursor()
    cursor.execute(
        "UPDATE capsules SET is_opened = TRUE WHERE token = %s", (token,)
    )
    mysql.connection.commit()
    cursor.close()