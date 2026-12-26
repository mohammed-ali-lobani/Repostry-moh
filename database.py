from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# قاعدة بيانات SQLite محلية (يمكن تغيير الاسم لقاعدة اختبار معزولة)
DATABASE_URL = "sqlite:///./issues.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},  # مطلوب مع SQLite في FastAPI
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()