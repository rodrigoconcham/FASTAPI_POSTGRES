from sqlalchemy import create_engine    
from  sqlalchemy.orm import sessionmaker, declarative_base  

SQLALCHEMY_DATABASE_URL = "postgresql://postgres:admin@localhost:5432/bookstore"

# engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Crear engine con configuración de codificación
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={
        "client_encoding": "utf8"
    },
    echo=False  # Cambia a True si quieres ver las queries SQL
)


SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()   


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()  

def create_table():
    Base.metadata.create_all(bind=engine)
