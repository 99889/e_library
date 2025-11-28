"""
Test script to verify the setup of the E-Library Admin Backend
"""
import sys
import os

def test_imports():
    """Test if all required modules can be imported"""
    try:
        import fastapi
        print("✓ FastAPI imported successfully")
    except ImportError as e:
        print("✗ Failed to import FastAPI:", e)
        return False
    
    try:
        import sqlalchemy
        print("✓ SQLAlchemy imported successfully")
    except ImportError as e:
        print("✗ Failed to import SQLAlchemy:", e)
        return False
    
    try:
        import psycopg2
        print("✓ psycopg2 imported successfully")
    except ImportError as e:
        print("✗ Failed to import psycopg2:", e)
        return False
    
    try:
        import alembic
        print("✓ Alembic imported successfully")
    except ImportError as e:
        print("✗ Failed to import Alembic:", e)
        return False
    
    return True

def test_local_modules():
    """Test if local modules can be imported"""
    try:
        # Add current directory to path
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        
        import models
        print("✓ Local models imported successfully")
        
        import schemas
        print("✓ Local schemas imported successfully")
        
        import database
        print("✓ Local database module imported successfully")
        
        import crud
        print("✓ Local CRUD module imported successfully")
        
        import routers
        print("✓ Local routers imported successfully")
        
        return True
    except ImportError as e:
        print("✗ Failed to import local module:", e)
        return False

def main():
    print("Testing E-Library Admin Backend Setup")
    print("=" * 40)
    
    imports_ok = test_imports()
    local_modules_ok = test_local_modules()
    
    if imports_ok and local_modules_ok:
        print("\n✓ All tests passed! Setup looks good.")
        return 0
    else:
        print("\n✗ Some tests failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())