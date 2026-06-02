import sqlite3

# Name of the SQLite database file
# SQLite will automatically create this file the first time the app runs
DB_NAME = "health_records.db"


def create_table():
    """
    Creates the patients table in the database.
    Called once when the app starts.
    IF NOT EXISTS ensures it won't overwrite existing data.
    """
    # 'with' block automatically closes the connection even if an error occurs
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()  # cursor is like a pen to write SQL commands

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS patients (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,  -- auto assigned (1, 2, 3...)
                full_name   TEXT NOT NULL,                      -- TEXT stores words/strings
                dob         TEXT NOT NULL,                      -- date stored as string (YYYY-MM-DD)
                email       TEXT NOT NULL UNIQUE,               -- UNIQUE prevents duplicate emails
                glucose     REAL NOT NULL,                      -- REAL stores decimal numbers
                haemoglobin REAL NOT NULL,
                cholesterol REAL NOT NULL,
                remarks     TEXT                                -- AI-generated prediction (can be empty initially)
            )
        """)

        conn.commit()  # save the changes to the database


def add_patient(full_name, dob, email, glucose, haemoglobin, cholesterol, remarks):
    """
    Inserts a new patient record into the database.
    Returns (True, success message) or (False, error message).
    """
    try:
        with sqlite3.connect(DB_NAME) as conn:
            cursor = conn.cursor()

            # We use ? placeholders instead of directly inserting values
            # This prevents SQL injection attacks — an important security practice
            cursor.execute("""
                INSERT INTO patients (full_name, dob, email, glucose, haemoglobin, cholesterol, remarks)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (full_name, dob, email, glucose, haemoglobin, cholesterol, remarks))

            conn.commit()  # save the new record

        return True, "Patient added successfully."

    except sqlite3.IntegrityError:
        # This error is raised when a duplicate email is inserted
        # because the email column has a UNIQUE constraint
        return False, "A patient with this email already exists."


def get_all_patients():
    """
    Returns all patient records from the database as a list of tuples.
    Each tuple represents one patient row.
    """
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM patients")
        rows = cursor.fetchall()  # fetchall() retrieves every row as a list of tuples

    return rows


def get_patient_by_id(patient_id):
    """
    Returns a single patient record matching the given ID.
    Used when loading data into the Edit form.
    """
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()

        # (patient_id,) is a tuple — required even for a single value in SQLite
        cursor.execute("SELECT * FROM patients WHERE id = ?", (patient_id,))
        row = cursor.fetchone()  # fetchone() returns just one matching row

    return row  # returns None if no patient found with that ID


def update_patient(patient_id, full_name, dob, email, glucose, haemoglobin, cholesterol, remarks):
    """
    Updates an existing patient record identified by their ID.
    All fields are updated at once.
    """
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE patients
            SET full_name=?, dob=?, email=?, glucose=?, haemoglobin=?, cholesterol=?, remarks=?
            WHERE id=?
        """, (full_name, dob, email, glucose, haemoglobin, cholesterol, remarks, patient_id))
        # patient_id is at the end because it matches the WHERE id=? placeholder

        conn.commit()  # save the updated record


def delete_patient(patient_id):
    """
    Permanently deletes a patient record from the database by their ID.
    This action cannot be undone.
    """
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()

        cursor.execute("DELETE FROM patients WHERE id = ?", (patient_id,))

        conn.commit()  # confirm and save the deletion