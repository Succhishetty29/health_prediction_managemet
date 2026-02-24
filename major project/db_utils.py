import mysql.connector
from mysql.connector import Error

DB_CONFIG = {
    'host': 'localhost',
    'database': 'health_prediction',
    'user': 'root',
    'password': '' # Assuming XAMPP default root has no password. Adjust if yours has one.
}

def connect_db():
    """Establishes a connection to the MySQL database."""
    conn = None
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        if conn.is_connected():
            print(f"Connected to MySQL database: {DB_CONFIG['database']}")
        return conn
    except Error as e:
        print(f"Error connecting to MySQL database: {e}")
        return None

def create_all_tables(): # Renamed to create_all_tables to reflect new responsibility
    """Creates the users and prediction_history tables if they do not exist."""
    conn = connect_db()
    if conn:
        try:
            cursor = conn.cursor()
            create_table_query_users = """
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(255) NOT NULL UNIQUE,
                name VARCHAR(255),
                email VARCHAR(255),
                password VARCHAR(255) NOT NULL
            );
            """
            create_table_query_admin_users = """
            CREATE TABLE IF NOT EXISTS admin_users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(255) NOT NULL UNIQUE,
                name VARCHAR(255),
                email VARCHAR(255),
                password VARCHAR(255) NOT NULL
            );
            """
            create_table_query_history = """
            CREATE TABLE IF NOT EXISTS prediction_history (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                prediction_type VARCHAR(100) NOT NULL,
                input_data TEXT,
                prediction_result TEXT,
                confidence FLOAT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            );
            """
            cursor.execute(create_table_query_users)
            cursor.execute(create_table_query_admin_users)
            cursor.execute(create_table_query_history)
            conn.commit()
            print("Users, Admin Users and Prediction History tables checked/created successfully.")
        except Error as e:
            print(f"Error creating tables: {e}")
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()

def add_admin(username, name, email, hashed_password):
    """Adds a new admin user to the database. Returns (True, None) on success, (False, error_message) on failure."""
    conn = connect_db()
    if conn:
        try:
            cursor = conn.cursor()
            insert_query = "INSERT INTO admin_users (username, name, email, password) VALUES (%s, %s, %s, %s)"
            cursor.execute(insert_query, (username, name, email, hashed_password))
            conn.commit()
            print(f"Admin user '{username}' added to database.")
            return True, None
        except Error as e:
            print(f"Error adding admin user '{username}': {e}")
            if "Duplicate entry" in str(e) and "for key 'username'" in str(e):
                return False, "Admin username already exists."
            return False, f"Database error: {e}"
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()
    return False, "Failed to connect to the database."

def get_admin(username):
    """Retrieves admin user details from the database by username. Returns (True, user_data) on success, (False, error_message) if not found or error."""
    conn = connect_db()
    if conn:
        try:
            cursor = conn.cursor(dictionary=True) # Return rows as dictionaries
            select_query = "SELECT id, username, name, email, password FROM admin_users WHERE username = %s"
            cursor.execute(select_query, (username,))
            user = cursor.fetchone()
            if user:
                return True, user
            return False, "Admin user not found."
        except Error as e:
            print(f"Error retrieving admin user '{username}': {e}")
            return False, f"Database error: {e}"
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()
    return False, "Failed to connect to the database."

def add_user(username, name, email, hashed_password):
    """Adds a new user to the database. Returns (True, None) on success, (False, error_message) on failure."""
    conn = connect_db()
    if conn:
        try:
            cursor = conn.cursor()
            insert_query = "INSERT INTO users (username, name, email, password) VALUES (%s, %s, %s, %s)"
            cursor.execute(insert_query, (username, name, email, hashed_password))
            conn.commit()
            print(f"User '{username}' added to database.")
            return True, None
        except Error as e:
            print(f"Error adding user '{username}': {e}")
            if "Duplicate entry" in str(e) and "for key 'username'" in str(e):
                return False, "Username already exists."
            return False, f"Database error: {e}"
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()
    return False, "Failed to connect to the database."

def get_user(username):
    """Retrieves user details from the database by username. Returns (True, user_data) on success, (False, error_message) if not found or error."""
    conn = connect_db()
    if conn:
        try:
            cursor = conn.cursor(dictionary=True) # Return rows as dictionaries
            select_query = "SELECT id, username, name, email, password FROM users WHERE username = %s"
            cursor.execute(select_query, (username,))
            user = cursor.fetchone()
            if user:
                return True, user
            return False, "User not found."
        except Error as e:
            print(f"Error retrieving user '{username}': {e}")
            return False, f"Database error: {e}"
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()
    return False, "Failed to connect to the database."

def save_prediction_history(user_id, prediction_type, input_data, prediction_result, confidence):
    """Saves a prediction record to the database."""
    conn = connect_db()
    if conn:
        try:
            cursor = conn.cursor()
            insert_query = """
            INSERT INTO prediction_history (user_id, prediction_type, input_data, prediction_result, confidence)
            VALUES (%s, %s, %s, %s, %s)
            """
            cursor.execute(insert_query, (user_id, prediction_type, input_data, prediction_result, confidence))
            conn.commit()
            print(f"Prediction history saved for user_id {user_id} ({prediction_type}).")
            return True
        except Error as e:
            print(f"Error saving prediction history for user_id {user_id}: {e}")
            return False
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()
    return False

def get_user_history(user_id):
    """Retrieves prediction history for a specific user."""
    conn = connect_db()
    if conn:
        try:
            cursor = conn.cursor(dictionary=True)
            select_query = "SELECT prediction_type, input_data, prediction_result, confidence, timestamp FROM prediction_history WHERE user_id = %s ORDER BY timestamp DESC"
            cursor.execute(select_query, (user_id,))
            history = cursor.fetchall()
            return True, history
        except Error as e:
            print(f"Error retrieving history for user_id {user_id}: {e}")
            return False, f"Database error: {e}"
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()
    return False, "Failed to connect to the database."

def get_all_prediction_history():
    """Retrieves all prediction records from the database."""
    conn = connect_db()
    if conn:
        try:
            cursor = conn.cursor(dictionary=True)
            # Join with users table to get username
            select_query = """
            SELECT ph.id, u.username, ph.prediction_type, ph.input_data, ph.prediction_result, ph.confidence, ph.timestamp
            FROM prediction_history ph
            JOIN users u ON ph.user_id = u.id
            ORDER BY ph.timestamp DESC
            """
            cursor.execute(select_query)
            history = cursor.fetchall()
            return True, history
        except Error as e:
            print(f"Error retrieving all prediction history: {e}")
            return False, f"Database error: {e}"
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()
    return False, "Failed to connect to the database."

def get_all_users():
    """Retrieves all registered users from the database."""
    conn = connect_db()
    if conn:
        try:
            cursor = conn.cursor(dictionary=True)
            select_query = "SELECT id, username, name, email FROM users ORDER BY username ASC"
            cursor.execute(select_query)
            users = cursor.fetchall()
            return True, users
        except Error as e:
            print(f"Error retrieving all users: {e}")
            return False, f"Database error: {e}"
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()
    return False, "Failed to connect to the database."

# Ensure the users table exists when db_utils is imported
if __name__ == '__main__':
    create_all_tables()
    # Example usage (for testing db_utils directly)
    # from passlib.context import CryptContext
    # pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")
    # hashed_pass = pwd_context.hash("testpass")
    # add_user("testuser", "Test User", "test@example.com", hashed_pass)
    # user_data = get_user("testuser")
    # print(user_data)
