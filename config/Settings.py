class DatabaseConfig:
    """Database configuration"""
    DB_NAME = 'bincom_db'
    DB_USER = 'abraham'
    DB_PASSWORD = 'bankole' # credentials exposed since this is a basic project
    DB_HOST = 'localhost'
    DB_PORT = 5432

class AppConfig:
    """Application configuration"""
    HTML_FILE_PATH = 'colors.html'
    BINARY_DIGITS = 4
    FIBONACCI_COUNT = 50