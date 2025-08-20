# idont feel good mr stark
import mysql.connector
from mysql.connector import Error
import re
from getpass import getpass
def creator():
    try:
        connection = mysql.connector.connect(
            host='127.0.0.1',
            user='root',
            password='Hosseini1376'
        )
        
        if connection.is_connected():
            cursor = connection.cursor()
            
            # Create database if not exists
            cursor.execute("CREATE DATABASE IF NOT EXISTS my_python_userpass")
            
            # Switch to the database
            cursor.execute("USE my_python_userpass")  # Fixed database name
            
            # Create table if not exists
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    email VARCHAR(255) PRIMARY KEY,
                    password VARCHAR(255) NOT NULL
                )
            """)
            connection.commit()  # Commit DDL statements
            print("Database setup completed successfully")
            
    except Error as e:
        print(f"Database error: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def insertto(email, password):
    try:
        connection = mysql.connector.connect(
            host='127.0.0.1',
            user='root',
            password='Hosseini1376',
            database='my_python_userpass'  # Match database name
        )
        
        cursor = connection.cursor()
        
        # Use parameterized query to prevent SQL injection
        query = "INSERT INTO users (email, password) VALUES (%s, %s)"
        cursor.execute(query, (email, password))
        connection.commit()  # Commit the transaction
        print("User registered successfully")
        
    except Error as e:
        print(f"Insertion error: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def validate_email(email):
    """Check if email is valid using regex"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email)

def validate_password(password):
    """Check if password contains both letters and numbers"""
    has_letter = any(c.isalpha() for c in password)
    has_number = any(c.isdigit() for c in password)
    return len(password) >= 8 and has_letter and has_number

print("Please create your account:")
print("--------------------------")
#database creation
creator()
# Email validation
while True:
    email = input("Enter your email address: ")
    if validate_email(email):
        break
    print("Invalid email format. Example: tony.stark@example.com")
    print("Please try again.\n")

# Password validation
while True:
    password = getpass("Enter your password (8+ chars with both letters and numbers): ")
    if validate_password(password):
        break
    
    # Detailed error messages
    errors = []
    if len(password) < 8:
        errors.append("must be at least 8 characters")
    if not any(c.isalpha() for c in password):
        errors.append("must contain at least one letter")
    if not any(c.isdigit() for c in password):
        errors.append("must contain at least one number")
    
    print(f"Invalid password: {', '.join(errors)}")
    print("Example of valid password: Secure123 or pass123word")
    print("Please try again.\n")

print("\nAccount created successfully!")
# inserting info into database
insertto(email,password)