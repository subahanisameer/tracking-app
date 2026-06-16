import sqlite3

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    role TEXT NOT NULL,
    available INTEGER DEFAULT 0
)
""")

cursor.execute("""
INSERT INTO users (name, role, available)
VALUES
('Alex Rivers', 'Senior Developer', 1),
('Samantha Chen', 'UX Designer', 0),
('Jordan Taylor', 'Project Manager', 1)
""")

conn.commit()
conn.close()

print("database successfully created")