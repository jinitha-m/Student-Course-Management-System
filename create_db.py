import sqlite3

# Create or connect to the database
con = sqlite3.connect("rms.db")
cur = con.cursor()

# Create the course table if it doesn't exist
cur.execute("""
CREATE TABLE IF NOT EXISTS course (
    cid INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE,
    duration TEXT,
    charges TEXT,
    description TEXT
)
""")

con.commit()

# Fetch all rows from the course table and print them
try:
    cur.execute("SELECT * FROM course")
    rows = cur.fetchall()

    if rows:
        print("Existing Courses:")
        for row in rows:
            print(row)
    else:
        print("No courses found in the database.")

except sqlite3.Error as e:
    print(f"Error: {e}")
finally:
    # Always close the connection
    con.close()
