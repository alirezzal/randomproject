import mysql.connector
from mysql.connector import Error

def get_db_connection():
    try:
        # I didnt know if I should put my user pass but i did it anyways
        return mysql.connector.connect(
            user='root',
            password='Hosseini1376',
            host='127.0.0.1',
            database= 'myimps'
        )
    except Error as e:
        print(f"Connection Error: {e}")
        return None

def display_sorted_employees():
    connection = get_db_connection()
    if not connection:
        return

    try:
        with connection.cursor() as cursor:

            # Main query with explicit casting (if needed)
            query = """
                SELECT name, height, weight 
                FROM employees 
                ORDER BY 
                    CAST(height AS SIGNED) DESC, 
                    CAST(weight AS SIGNED) ASC
            """
            
            cursor.execute(query)
            results = cursor.fetchall()

            print("Sorted Results:")
            
            for row in results:
                print(f"{row[0]}  {row[1]}  {row[2]}")

    except Error as e:
        print(f"Database error: {e}")
    finally:
        if connection.is_connected():
            connection.close()

display_sorted_employees()