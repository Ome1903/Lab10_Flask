import sqlite3

connection = sqlite3.connect("instance/app.db")
cursor = connection.cursor()

existing_columns = [
    row[1] for row in cursor.execute(
        "PRAGMA table_info(users)"
    ).fetchall()
]

if "role" not in existing_columns:
    cursor.execute(
        "ALTER TABLE users ADD COLUMN role VARCHAR(20) DEFAULT 'viewer'"
    )

if "display_name" not in existing_columns:
    cursor.execute(
        "ALTER TABLE users ADD COLUMN display_name VARCHAR(100)"
    )

if "image_filename" not in existing_columns:
    cursor.execute(
        "ALTER TABLE users ADD COLUMN image_filename VARCHAR(255)"
    )

connection.commit()
connection.close()

print("Database updated successfully.")