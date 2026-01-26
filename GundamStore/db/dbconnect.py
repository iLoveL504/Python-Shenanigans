import psycopg2
from psycopg2 import OperationalError

def create_connection():
    try:
        connection = psycopg2.connect(
            host="localhost",
            database="gundam",
            user="postgres",
            password="Anyasam101",
            port="5432"
        )
        print("Connection to PostgreSQL DB was successful")
        return connection
    except OperationalError as E:
        print(f"The {E} error occured")
        return None