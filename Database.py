
import os

from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# Locate environment file
BASE_DIR = Path(__file__).resolve().parent
ENV_FILE = BASE_DIR / "DB_Config.env"

#print("\n========== ENVIRONMENT CHECK ==========")

#print("Database.py location:", BASE_DIR)
#print("Environment file path:", ENV_FILE)
#print("Environment file exists:", ENV_FILE.exists())

# Load environment variables
loaded = load_dotenv(ENV_FILE)

#print("Environment variables loaded:", loaded)

# Read database configuration
DB_SERVER = os.getenv("DB_SERVER")
DB_NAME = os.getenv("DB_NAME")
DB_DRIVER = os.getenv("DB_DRIVER")

# Validate configuration
if not all([DB_SERVER, DB_NAME, DB_DRIVER]):
    raise ValueError("Database configuration is missing in .env")

# Create ODBC connection string
connection_string = (
    f"DRIVER={{{DB_DRIVER}}};"
    f"SERVER={DB_SERVER};"
    f"DATABASE={DB_NAME};"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

# Create SQLAlchemy connection URL
connection_url = URL.create(
    "mssql+pyodbc",
    query={"odbc_connect": connection_string}
)

# Create database engine
engine = create_engine(
    connection_url,
    echo=True
)

# Database session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for database models
class Base(DeclarativeBase):
    pass


# Database dependency
def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()
