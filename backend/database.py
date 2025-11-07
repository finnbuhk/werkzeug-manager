from sqlalchemy import create_engine, Column, Integer, String, DateTime, Boolean, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
import os

# Datenbank-Pfad
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "database", "werkzeug.db")
SQLALCHEMY_DATABASE_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class Mitarbeiter(Base):
    """Mitarbeiter-Modell"""
    __tablename__ = "mitarbeiter"

    id = Column(Integer, primary_key=True, index=True)
    benutzername = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    passwort_hash = Column(String, nullable=False)
    ist_admin = Column(Boolean, default=False)
    erstellt_am = Column(DateTime, default=datetime.utcnow)

    # Beziehung zu Ausleihen
    ausleihen = relationship("Ausleihe", back_populates="mitarbeiter")


class Werkzeug(Base):
    """Werkzeug-Modell"""
    __tablename__ = "werkzeuge"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    beschreibung = Column(String)
    qr_code = Column(String, unique=True, index=True, nullable=False)
    ist_verfuegbar = Column(Boolean, default=True)
    erstellt_am = Column(DateTime, default=datetime.utcnow)

    # Beziehung zu Ausleihen
    ausleihen = relationship("Ausleihe", back_populates="werkzeug")


class Ausleihe(Base):
    """Ausleihe-Modell für die Historie"""
    __tablename__ = "ausleihen"

    id = Column(Integer, primary_key=True, index=True)
    werkzeug_id = Column(Integer, ForeignKey("werkzeuge.id"), nullable=False)
    mitarbeiter_id = Column(Integer, ForeignKey("mitarbeiter.id"), nullable=False)
    ausgeliehen_am = Column(DateTime, default=datetime.utcnow)
    zurueckgegeben_am = Column(DateTime, nullable=True)
    ist_aktiv = Column(Boolean, default=True)

    # Beziehungen
    werkzeug = relationship("Werkzeug", back_populates="ausleihen")
    mitarbeiter = relationship("Mitarbeiter", back_populates="ausleihen")


def init_db():
    """Erstellt alle Tabellen"""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    Base.metadata.create_all(bind=engine)


def get_db():
    """Dependency für FastAPI"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
