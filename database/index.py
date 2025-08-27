import psycopg2

def get_connection():
    """Return a PostgreSQL database connection"""
    conn = psycopg2.connect(
        host="localhost",
        database="car_dealership",
        user="postgres",      
        password="7502"  
    )
    return conn
