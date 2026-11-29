import sqlite3

DATABASE_PATH = "instance/app.db"

connection = sqlite3.connect(DATABASE_PATH)
cursor = connection.cursor()

# Check which columns already exist
cursor.execute("PRAGMA table_info(users)")
columns = [column[1] for column in cursor.fetchall()]

# Add missing columns
if "role" not in columns:
    cursor.execute(
        "ALTER TABLE users ADD COLUMN role VARCHAR(20) DEFAULT 'viewer'"
    )
    print("Added role column.")

if "display_name" not in columns:
    cursor.execute(
        "ALTER TABLE users ADD COLUMN display_name VARCHAR(100)"
    )
    print("Added display_name column.")

if "image_filename" not in columns:
    cursor.execute(
        "ALTER TABLE users ADD COLUMN image_filename VARCHAR(255)"
    )
    print("Added image_filename column.")

connection.commit()
connection.close()

print("Database migration completed.")