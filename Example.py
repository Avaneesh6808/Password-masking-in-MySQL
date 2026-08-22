import mysql.connector
from password_manager import get_password

def connect_to_database():
    """
    Connects to the MySQL database using the provided credentials.
    """
    try:
        connection = mysql.connector.connect(
            host="localhost",  # Replace with your MySQL host
            user="Enter your username here",  # Replace with your MySQL username
            password=get_password(),
            database="Enter your database name here"  # Replace with your MySQL database name
        )
        if connection.is_connected():
            print("Connected to the database")
            return connection
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        return None

if __name__ == "__main__":
    connect_to_database()