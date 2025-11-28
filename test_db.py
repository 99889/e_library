"""
Test script to verify database connection for the E-Library Admin Backend
"""
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_database_connection():
    """Test if we can connect to the database"""
    try:
        from database import engine
        from sqlalchemy import text
        
        # Try to connect to the database
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            if result.fetchone()[0] == 1:
                print("✓ Database connection successful")
                return True
            else:
                print("✗ Unexpected result from database")
                return False
                
    except Exception as e:
        print(f"✗ Database connection failed: {e}")
        return False

def test_table_creation():
    """Test if we can create tables"""
    try:
        from database import Base
        from models import EBook, Category, Tag, Division, FAQ, Survey, ChatbotContent
        
        # This should not raise an exception
        print("✓ Table definitions are valid")
        return True
        
    except Exception as e:
        print(f"✗ Table creation test failed: {e}")
        return False

def main():
    print("Testing E-Library Admin Backend Database")
    print("=" * 40)
    
    connection_ok = test_database_connection()
    tables_ok = test_table_creation()
    
    if connection_ok and tables_ok:
        print("\n✓ All database tests passed!")
        return 0
    else:
        print("\n✗ Some database tests failed.")
        print("Please check your database configuration and ensure PostgreSQL is running.")
        return 1

if __name__ == "__main__":
    sys.exit(main())