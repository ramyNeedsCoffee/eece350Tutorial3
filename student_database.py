import sqlite3


# Database setup

# Use an in-memory SQLite database (useful for testing/demo)
connection = sqlite3.connect(":memory:")

# SQLite disables foreign key constraints by default
connection.execute("PRAGMA foreign_keys = ON;")

db = connection.cursor()


# Utility function


def display_table(cur, table):
    """Print all rows and column headers from a table."""
    cur.execute(f"SELECT * FROM {table}")
    records = cur.fetchall()
    headers = [col[0] for col in cur.description]

    print(f"\nTable: {table}")
    print(" | ".join(headers))
    print("-" * 30)

    for record in records:
        print(" | ".join(str(item) for item in record))


# Table creation


db.execute("""
CREATE TABLE student (
    studentID INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER
)
""")

db.execute("""
CREATE TABLE registered_courses (
    studentID INTEGER,
    courseID INTEGER,
    PRIMARY KEY (studentID, courseID),
    FOREIGN KEY (studentID) REFERENCES student(studentID)
)
""")

db.execute("""
CREATE TABLE grades (
    studentID INTEGER,
    courseID INTEGER,
    grade REAL,
    PRIMARY KEY (studentID, courseID),
    FOREIGN KEY (studentID, courseID)
        REFERENCES registered_courses(studentID, courseID)
)
""")


# Data insertion


student_data = [
    (1, "Alice", 20),
    (2, "Bob", 22),
    (3, "Charlie", 21)
]

db.executemany(
    "INSERT INTO student VALUES (?, ?, ?)",
    student_data
)

course_registrations = [
    (1, 101), (1, 102),
    (2, 102), (2, 201),
    (3, 201), (3, 202)
]

db.executemany(
    "INSERT INTO registered_courses VALUES (?, ?)",
    course_registrations
)

grade_data = [
    (1, 101, 90),
    (1, 102, 84),
    (2, 102, 92),
    (2, 201, 85),
    (3, 201, 75),
    (3, 202, 68)
]

db.executemany(
    "INSERT INTO grades VALUES (?, ?, ?)",
    grade_data
)

connection.commit()


# Table inspection


display_table(db, "student")
display_table(db, "registered_courses")
display_table(db, "grades")


# Queries


# Highest grade earned by each student
print("\nMaximum grade per student:")
db.execute("""
SELECT g.studentID, g.courseID, g.grade
FROM grades g
JOIN (
    SELECT studentID, MAX(grade) AS highest_grade
    FROM grades
    GROUP BY studentID
) sub
ON g.studentID = sub.studentID
AND g.grade = sub.highest_grade
""")

for result in db.fetchall():
    print(result)

# Average grade per student
print("\nAverage grade per student:")
db.execute("""
SELECT studentID, AVG(grade)
FROM grades
GROUP BY studentID
""")

for result in db.fetchall():
    print(result)


# Cleanup


connection.close()