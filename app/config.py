import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL", "postgresql://student_user:student_pass@localhost:5432/student_db"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
