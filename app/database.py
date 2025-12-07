from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# URL format: mysql+pymysql://<username>:<password>@<host>/<db_name>
# IMPORTANT: Replace with your actual MySQL credentials
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:@localhost/py_db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
