import psycopg2
from typing import Dict


class DatabaseManager:
    # handle postgresql db operations
    def __init__(self, dbname: str, user: str, password: str,
                 host: str = 'localhost', port: int = 5432):
        self.connection_params = {
            'dbname': dbname,
            'user': user,
            'password': password,
            'host': host,
            'port': port
        }
        self.connection = None
        self.cursor = None

    def connect(self):
        # connect to db
        try:
            self.connection = psycopg2.connect(**self.connection_params)
            self.cursor = self.connection.cursor()
            print("✓ Database connection established")
        except Exception as e:
            print(f"✗ Error connecting to database: {e}")
            raise

    def create_table(self):
        create_query = """
        CREATE TABLE IF NOT EXISTS colors (
            id SERIAL PRIMARY KEY,
            color_name VARCHAR(50) UNIQUE NOT NULL,
            frequency INTEGER NOT NULL
        )
        """
        try:
            self.cursor.execute(create_query)
            self.connection.commit()
            print("✓ Table ready")
        except Exception as e:
            print(f"✗ Error creating table: {e}")
            raise

    # QUESTION 6
    def save_colors(self, color_frequencies: Dict[str, int]):
        # save color and freqeuncies frequencies to database
        insert_query = """
        INSERT INTO colors (color_name, frequency) 
        VALUES (%s, %s)
        ON CONFLICT (color_name) 
        DO UPDATE SET frequency = EXCLUDED.frequency
        """

        try:
            for color, freq in color_frequencies.items():
                self.cursor.execute(insert_query, (color, freq))
            self.connection.commit()
            print(f"Saved {len(color_frequencies)} colors to database")
        except Exception as e:
            print(f"Error saving colors: {e}")
            self.connection.rollback()
            raise

    def close(self):
        # terminate db connection
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()
        print("Database connection closed")