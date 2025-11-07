from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class MitarbeiterBase(BaseModel):
    benutzername: str
    name: str


class MitarbeiterCreate(MitarbeiterBase):
    passwort: str
    ist_admin: bool = False


class MitarbeiterResponse(MitarbeiterBase):
    id: int
    ist_admin: bool
    erstellt_am: datetime

    class Config:
        from_attributes = True


class WerkzeugBase(BaseModel):
    name: str
    beschreibung: Optional[str] = None


class WerkzeugCreate(WerkzeugBase):
    pass


class WerkzeugResponse(WerkzeugBase):
    id: int
    qr_code: str
    ist_verfuegbar: bool
    erstellt_am: datetime
    aktuelle_ausleihe: Optional[dict] = None

    class Config:
        from_attributes = True


class AusleiheResponse(BaseModel):
    id: int
    werkzeug_id: int
    mitarbeiter_id: int
    ausgeliehen_am: datetime
    zurueckgegeben_am: Optional[datetime]
    ist_aktiv: bool
    werkzeug_name: Optional[str] = None
    mitarbeiter_name: Optional[str] = None

    class Config:
        from_attributes = True


class LoginRequest(BaseModel):
    benutzername: str
    passwort: str


class QRScanRequest(BaseModel):
    qr_code: str
