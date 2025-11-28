# EaseOps E-Library Admin Backend

Admin backend for the EaseOps E-Library project, built with FastAPI and PostgreSQL.

## Features

- eBook management (CRUD operations with PDF upload)
- Category and tag management
- Division management
- FAQ, survey, and chatbot content management
- RESTful API with automatic documentation
- Database migrations with Alembic

## Setup

1. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

2. Activate the virtual environment:
   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up PostgreSQL:
   - Install PostgreSQL
   - Create a database named `elibrary_db`
   - Update database credentials in `database.py` and `alembic.ini`

5. Run database migrations:
   ```bash
   alembic upgrade head
   ```

6. Start the server:
   ```bash
   python main.py
   ```
   Or with uvicorn:
   ```bash
   uvicorn main:app --reload
   ```

## API Documentation

- Interactive API docs: http://localhost:8000/docs
- Alternative docs: http://localhost:8000/redoc

## Project Structure

- `main.py`: Application entry point
- `models.py`: Database models
- `schemas.py`: Pydantic schemas
- `database.py`: Database configuration
- `crud.py`: CRUD operations
- `routers.py`: API routes
- `alembic/`: Database migrations
- `uploads/`: Uploaded files