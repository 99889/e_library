#!/usr/bin/env python3
"""
Startup script for the EaseOps E-Library Admin Backend
"""
import os
import sys
import subprocess

def main():
    print("EaseOps E-Library Admin Backend Startup Script")
    print("=" * 50)
    
    # Check if virtual environment exists
    if not os.path.exists("venv"):
        print("Creating virtual environment...")
        subprocess.run([sys.executable, "-m", "venv", "venv"])
        print("Virtual environment created.")
    
    # Activate virtual environment and install dependencies
    print("Installing dependencies...")
    if os.name == 'nt':  # Windows
        pip_path = "venv\\Scripts\\pip"
    else:  # Unix/Linux/MacOS
        pip_path = "venv/bin/pip"
    
    subprocess.run([pip_path, "install", "-r", "requirements.txt"])
    print("Dependencies installed.")
    
    # Check if database migrations exist
    if not os.path.exists("alembic/versions") or not os.listdir("alembic/versions"):
        print("Generating initial migration...")
        alembic_path = pip_path.replace("pip", "alembic")
        subprocess.run([alembic_path, "revision", "--autogenerate", "-m", "Initial migration"])
        print("Initial migration generated.")
    
    print("\nSetup complete!")
    print("\nTo start the server, run:")
    if os.name == 'nt':  # Windows
        print("  venv\\Scripts\\python main.py")
        print("Or with uvicorn:")
        print("  venv\\Scripts\\uvicorn main:app --reload")
    else:  # Unix/Linux/MacOS
        print("  venv/bin/python main.py")
        print("Or with uvicorn:")
        print("  venv/bin/uvicorn main:app --reload")

if __name__ == "__main__":
    main()