import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# 1. Fetch the database URL from the Docker environment variables
# Fallback to localhost if running outside of Docker for testing
DATABASE_URL = os.getenv(
    "DATABASE_URL", 
    "postgresql://postgres:supersecretpassword@localhost:5432/dashboard_db"
)

# 2. Create the SQLAlchemy engine (the actual connection)
engine = create_engine(DATABASE_URL)

# 3. Create a session factory (opens temporary conversations with the DB)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Create the base class that our database models will inherit from
Base = declarative_base()

# 5. Dependency function to provide a database session to our API routes
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()