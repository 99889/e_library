# Database Setup Guide for E-Library Admin Backend

## Prerequisites

1. Install PostgreSQL on your system
2. Make sure PostgreSQL service is running

## Setting up the Database

### Option 1: Using psql command line

1. Open a terminal/command prompt
2. Connect to PostgreSQL as a superuser:
   ```bash
   psql -U postgres
   ```

3. Create the database:
   ```sql
   CREATE DATABASE elibrary_db;
   ```

4. Create a user for the application:
   ```sql
   CREATE USER elibrary_user WITH PASSWORD 'your_secure_password';
   ```

5. Grant privileges:
   ```sql
   GRANT ALL PRIVILEGES ON DATABASE elibrary_db TO elibrary_user;
   ```

6. Exit psql:
   ```sql
   \q
   ```

### Option 2: Using pgAdmin

1. Open pgAdmin
2. Right-click on "Databases" and select "Create" > "Database"
3. Enter "elibrary_db" as the database name
4. Go to the "Security" tab and create a new user:
   - Name: elibrary_user
   - Password: your_secure_password
5. Grant all privileges on the database to the user

## Updating Configuration Files

After setting up the database, update the following files with your actual database credentials:

### 1. Update `database.py`:

Change the DATABASE_URL line to:
```python
DATABASE_URL = os.getenv(
    "DATABASE_URL", 
    "postgresql://elibrary_user:your_secure_password@localhost:5432/elibrary_db"
)
```

### 2. Update `alembic.ini`:

Change the sqlalchemy.url line to:
```ini
sqlalchemy.url = postgresql://elibrary_user:your_secure_password@localhost:5432/elibrary_db
```

## Running Migrations

After updating the configuration files, run the migrations:

```bash
alembic upgrade head
```

This will create all the necessary tables in your database.