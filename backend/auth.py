import bcrypt
from jose import JWTError, jwt
from datetime import datetime, timedelta
from typing import Optional

# Sicherheits-Konfiguration
SECRET_KEY = "ihre-geheime-schluessel-aendern-sie-dies-in-produktion"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 480  # 8 Stunden


def hash_passwort(passwort: str) -> str:
    """Erstellt einen Hash aus dem Passwort"""
    password_bytes = passwort.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)
    return hashed.decode('utf-8')


def verify_passwort(plain_passwort: str, hashed_passwort: str) -> bool:
    """Überprüft das Passwort gegen den Hash"""
    password_bytes = plain_passwort.encode('utf-8')
    hashed_bytes = hashed_passwort.encode('utf-8')
    return bcrypt.checkpw(password_bytes, hashed_bytes)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """Erstellt ein JWT Token"""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def decode_token(token: str) -> Optional[dict]:
    """Dekodiert und validiert ein JWT Token"""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None
