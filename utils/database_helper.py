"""
Database helper utilities (optional)
"""
import sqlite3
import os
from config.config import Config

class DatabaseHelper:
    """Database helper for test data management"""
    
    def __init__(self, db_path="test_data.db"):
        self.db_path = os.path.join("data", db_path)
        self.connection = None
        self.create_database()
    
    def create_database(self):
        """Create database and tables if they don't exist"""
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        
        self.connection = sqlite3.connect(self.db_path)
        cursor = self.connection.cursor()
        
        # Create users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                first_name TEXT,
                last_name TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create test_results table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS test_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                test_name TEXT NOT NULL,
                status TEXT NOT NULL,
                execution_time REAL,
                error_message TEXT,
                executed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        self.connection.commit()
    
    def insert_user(self, email, password, first_name=None, last_name=None):
        """Insert user data"""
        cursor = self.connection.cursor()
        cursor.execute('''
            INSERT OR REPLACE INTO users (email, password, first_name, last_name)
            VALUES (?, ?, ?, ?)
        ''', (email, password, first_name, last_name))
        self.connection.commit()
        return cursor.lastrowid
    
    def get_user(self, email):
        """Get user by email"""
        cursor = self.connection.cursor()
        cursor.execute('SELECT * FROM users WHERE email = ?', (email,))
        return cursor.fetchone()
    
    def insert_test_result(self, test_name, status, execution_time=None, error_message=None):
        """Insert test result"""
        cursor = self.connection.cursor()
        cursor.execute('''
            INSERT INTO test_results (test_name, status, execution_time, error_message)
            VALUES (?, ?, ?, ?)
        ''', (test_name, status, execution_time, error_message))
        self.connection.commit()
        return cursor.lastrowid
    
    def get_test_results(self, limit=100):
        """Get recent test results"""
        cursor = self.connection.cursor()
        cursor.execute('''
            SELECT * FROM test_results 
            ORDER BY executed_at DESC 
            LIMIT ?
        ''', (limit,))
        return cursor.fetchall()
    
    def cleanup_old_results(self, days=30):
        """Cleanup old test results"""
        cursor = self.connection.cursor()
        cursor.execute('''
            DELETE FROM test_results 
            WHERE executed_at < datetime('now', '-{} days')
        '''.format(days))
        self.connection.commit()
        return cursor.rowcount
    
    def close(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
    
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()

# Example usage
if __name__ == "__main__":
    with DatabaseHelper() as db:
        # Insert sample users
        db.insert_user("test1@example.com", "password123", "John", "Doe")
        db.insert_user("test2@example.com", "password456", "Jane", "Smith")
        
        # Insert sample test results
        db.insert_test_result("test_login_valid", "PASSED", 2.5)
        db.insert_test_result("test_login_invalid", "FAILED", 1.8, "Login failed with invalid credentials")
        
        # Get results
        results = db.get_test_results(10)
        for result in results:
            print(result)