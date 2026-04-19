from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# 🔹 PostgreSQL connection
DATABASE_URL = "postgresql://postgres:postgres@localhost:5432/cars_db"

# 🔹 Engine
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True  # ✅ helps avoid stale connections
)

# 🔹 Session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# 🔹 Base model
Base = declarative_base()


# 🔥 IMPORTANT: DB Dependency (THIS FIXES YOUR ERROR)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()