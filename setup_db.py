import sqlite3

# Connect to (or create) a database file called school.db
conn = sqlite3.connect("school.db")
cursor = conn.cursor()

# Create a students table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER,
    grade TEXT
)
""")

# Create a scores table
cursor.execute("""
CREATE TABLE IF NOT EXISTS scores (
    id INTEGER PRIMARY KEY,
    student_id INTEGER,
    subject TEXT,
    score INTEGER,
    FOREIGN KEY (student_id) REFERENCES students(id)
)
""")

# Create a teachers table
cursor.execute("""
CREATE TABLE IF NOT EXISTS teachers (
    id INTEGER PRIMARY KEY,
    name TEXT,
    subject TEXT
)
""")

# Insert sample data - students
students = [
    (1, "Ali Khan", 20, "A"),
    (2, "Sara Ahmed", 21, "B"),
    (3, "Bilal Raza", 19, "A"),
    (4, "Fatima Noor", 22, "C"),
    (5, "Usman Tariq", 20, "B"),
]
cursor.executemany("INSERT OR IGNORE INTO students VALUES (?, ?, ?, ?)", students)

# Insert sample data - scores
scores = [
    (1, 1, "Math", 95),
    (2, 1, "English", 88),
    (3, 2, "Math", 72),
    (4, 2, "English", 91),
    (5, 3, "Math", 85),
    (6, 3, "English", 78),
    (7, 4, "Math", 60),
    (8, 4, "English", 65),
    (9, 5, "Math", 90),
    (10, 5, "English", 83),
]
cursor.executemany("INSERT OR IGNORE INTO scores VALUES (?, ?, ?, ?)", scores)

# Insert sample data - teachers
teachers = [
    (1, "Sir Khuram raza", "Math"),
    (2, "Ma'am Ayesha", "English"),
]
cursor.executemany("INSERT OR IGNORE INTO teachers VALUES (?, ?, ?)", teachers)

conn.commit()
conn.close()
print(" Database created successfully! Check school.db in your folder.")