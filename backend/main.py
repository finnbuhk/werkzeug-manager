from fastapi import FastAPI, Depends, HTTPException, status, Cookie
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse, StreamingResponse
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from typing import Optional
import qrcode
import io
import os
import uuid

from database import get_db, init_db, Mitarbeiter, Werkzeug, Ausleihe
from schemas import (
    MitarbeiterCreate, MitarbeiterResponse, WerkzeugCreate,
    WerkzeugResponse, AusleiheResponse, LoginRequest, QRScanRequest
)
from auth import hash_passwort, verify_passwort, create_access_token, decode_token

app = FastAPI(title="Werkzeug-Manager")

# Statische Dateien und Templates
frontend_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend")
app.mount("/static", StaticFiles(directory=os.path.join(frontend_path, "static")), name="static")


@app.on_event("startup")
async def startup_event():
    """Initialisiert die Datenbank beim Start"""
    init_db()

    # Erstelle Admin-Benutzer falls noch keiner existiert
    db = next(get_db())
    admin = db.query(Mitarbeiter).filter(Mitarbeiter.benutzername == "admin").first()
    if not admin:
        admin = Mitarbeiter(
            benutzername="admin",
            name="Administrator",
            passwort_hash=hash_passwort("admin123"),
            ist_admin=True
        )
        db.add(admin)
        db.commit()
        print("Admin-Benutzer erstellt: admin / admin123")


def get_current_user(token: Optional[str] = Cookie(None), db: Session = Depends(get_db)):
    """Holt den aktuellen Benutzer aus dem Cookie-Token"""
    if not token:
        raise HTTPException(status_code=401, detail="Nicht angemeldet")

    payload = decode_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Ungültiges Token")

    user_id = payload.get("sub")
    if not user_id:
        raise HTTPException(status_code=401, detail="Ungültiges Token")

    user = db.query(Mitarbeiter).filter(Mitarbeiter.id == int(user_id)).first()
    if not user:
        raise HTTPException(status_code=401, detail="Benutzer nicht gefunden")

    return user


# ===== FRONTEND ROUTES =====

@app.get("/", response_class=HTMLResponse)
async def root():
    """Leitet zur Login-Seite weiter"""
    with open(os.path.join(frontend_path, "templates", "login.html"), "r", encoding="utf-8") as f:
        return f.read()


@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard():
    """Dashboard-Seite"""
    with open(os.path.join(frontend_path, "templates", "dashboard.html"), "r", encoding="utf-8") as f:
        return f.read()


@app.get("/scanner", response_class=HTMLResponse)
async def scanner():
    """QR-Scanner-Seite"""
    with open(os.path.join(frontend_path, "templates", "scanner.html"), "r", encoding="utf-8") as f:
        return f.read()


@app.get("/admin", response_class=HTMLResponse)
async def admin_page():
    """Admin-Seite"""
    with open(os.path.join(frontend_path, "templates", "admin.html"), "r", encoding="utf-8") as f:
        return f.read()


@app.get("/qrcodes", response_class=HTMLResponse)
async def qrcodes_page():
    """QR-Codes-Übersichtsseite"""
    with open(os.path.join(frontend_path, "templates", "qrcodes.html"), "r", encoding="utf-8") as f:
        return f.read()


# ===== AUTH ENDPOINTS =====

@app.post("/api/login")
async def login(login_data: LoginRequest, db: Session = Depends(get_db)):
    """Login-Endpoint"""
    user = db.query(Mitarbeiter).filter(Mitarbeiter.benutzername == login_data.benutzername).first()

    if not user or not verify_passwort(login_data.passwort, user.passwort_hash):
        raise HTTPException(status_code=401, detail="Benutzername oder Passwort falsch")

    token = create_access_token(data={"sub": str(user.id), "name": user.name, "admin": user.ist_admin})

    response = JSONResponse(content={
        "message": "Login erfolgreich",
        "user": {
            "id": user.id,
            "name": user.name,
            "ist_admin": user.ist_admin
        }
    })
    response.set_cookie(key="token", value=token, httponly=True, max_age=28800)  # 8 Stunden
    return response


@app.post("/api/logout")
async def logout():
    """Logout-Endpoint"""
    response = JSONResponse(content={"message": "Logout erfolgreich"})
    response.delete_cookie(key="token")
    return response


@app.get("/api/me")
async def get_me(current_user: Mitarbeiter = Depends(get_current_user)):
    """Gibt den aktuellen Benutzer zurück"""
    return {
        "id": current_user.id,
        "benutzername": current_user.benutzername,
        "name": current_user.name,
        "ist_admin": current_user.ist_admin
    }


# ===== WERKZEUG ENDPOINTS =====

@app.get("/api/werkzeuge", response_model=list[WerkzeugResponse])
async def get_werkzeuge(
    current_user: Mitarbeiter = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Listet alle Werkzeuge auf"""
    werkzeuge = db.query(Werkzeug).all()

    result = []
    for werkzeug in werkzeuge:
        aktuelle_ausleihe = db.query(Ausleihe).filter(
            Ausleihe.werkzeug_id == werkzeug.id,
            Ausleihe.ist_aktiv == True
        ).first()

        werkzeug_dict = {
            "id": werkzeug.id,
            "name": werkzeug.name,
            "beschreibung": werkzeug.beschreibung,
            "qr_code": werkzeug.qr_code,
            "ist_verfuegbar": werkzeug.ist_verfuegbar,
            "erstellt_am": werkzeug.erstellt_am,
            "aktuelle_ausleihe": None
        }

        if aktuelle_ausleihe:
            werkzeug_dict["aktuelle_ausleihe"] = {
                "mitarbeiter_name": aktuelle_ausleihe.mitarbeiter.name,
                "ausgeliehen_am": aktuelle_ausleihe.ausgeliehen_am.isoformat()
            }

        result.append(werkzeug_dict)

    return result


@app.post("/api/werkzeuge", response_model=WerkzeugResponse)
async def create_werkzeug(
    werkzeug: WerkzeugCreate,
    current_user: Mitarbeiter = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Erstellt ein neues Werkzeug (nur Admin)"""
    if not current_user.ist_admin:
        raise HTTPException(status_code=403, detail="Keine Berechtigung")

    # Generiere eindeutigen QR-Code
    qr_code = f"TOOL-{uuid.uuid4().hex[:8].upper()}"

    new_werkzeug = Werkzeug(
        name=werkzeug.name,
        beschreibung=werkzeug.beschreibung,
        qr_code=qr_code
    )
    db.add(new_werkzeug)
    db.commit()
    db.refresh(new_werkzeug)

    return new_werkzeug


@app.delete("/api/werkzeuge/{werkzeug_id}")
async def delete_werkzeug(
    werkzeug_id: int,
    current_user: Mitarbeiter = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Löscht ein Werkzeug (nur Admin)"""
    if not current_user.ist_admin:
        raise HTTPException(status_code=403, detail="Keine Berechtigung")

    werkzeug = db.query(Werkzeug).filter(Werkzeug.id == werkzeug_id).first()
    if not werkzeug:
        raise HTTPException(status_code=404, detail="Werkzeug nicht gefunden")

    if not werkzeug.ist_verfuegbar:
        raise HTTPException(status_code=400, detail="Werkzeug ist noch ausgeliehen")

    db.delete(werkzeug)
    db.commit()

    return {"message": "Werkzeug gelöscht"}


@app.get("/api/werkzeuge/{werkzeug_id}/qrcode")
async def get_qr_code(
    werkzeug_id: int,
    current_user: Mitarbeiter = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Generiert QR-Code für ein Werkzeug"""
    werkzeug = db.query(Werkzeug).filter(Werkzeug.id == werkzeug_id).first()
    if not werkzeug:
        raise HTTPException(status_code=404, detail="Werkzeug nicht gefunden")

    # QR-Code generieren
    qr = qrcode.QRCode(version=1, box_size=10, border=4)
    qr.add_data(werkzeug.qr_code)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")

    # Als Bytes zurückgeben
    buf = io.BytesIO()
    img.save(buf, format='PNG')
    buf.seek(0)

    return StreamingResponse(buf, media_type="image/png",
                           headers={"Content-Disposition": f"inline; filename={werkzeug.name.replace(' ', '_')}_QR.png"})


# ===== QR-SCAN ENDPOINT =====

@app.post("/api/scan")
async def scan_qr(
    scan_data: QRScanRequest,
    current_user: Mitarbeiter = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Verarbeitet einen QR-Code Scan (Ausleihe/Rückgabe)"""
    werkzeug = db.query(Werkzeug).filter(Werkzeug.qr_code == scan_data.qr_code).first()

    if not werkzeug:
        raise HTTPException(status_code=404, detail="Werkzeug nicht gefunden")

    # Prüfe ob Werkzeug aktuell ausgeliehen ist
    aktuelle_ausleihe = db.query(Ausleihe).filter(
        Ausleihe.werkzeug_id == werkzeug.id,
        Ausleihe.ist_aktiv == True
    ).first()

    if aktuelle_ausleihe:
        # RÜCKGABE
        if aktuelle_ausleihe.mitarbeiter_id != current_user.id:
            raise HTTPException(
                status_code=403,
                detail=f"Werkzeug ist von {aktuelle_ausleihe.mitarbeiter.name} ausgeliehen"
            )

        aktuelle_ausleihe.zurueckgegeben_am = datetime.utcnow()
        aktuelle_ausleihe.ist_aktiv = False
        werkzeug.ist_verfuegbar = True
        db.commit()

        return {
            "action": "returned",
            "message": f"{werkzeug.name} wurde zurückgegeben",
            "werkzeug": werkzeug.name
        }
    else:
        # AUSLEIHE
        neue_ausleihe = Ausleihe(
            werkzeug_id=werkzeug.id,
            mitarbeiter_id=current_user.id
        )
        werkzeug.ist_verfuegbar = False
        db.add(neue_ausleihe)
        db.commit()

        return {
            "action": "borrowed",
            "message": f"{werkzeug.name} wurde ausgeliehen",
            "werkzeug": werkzeug.name
        }


# ===== AUSLEIHE HISTORIE =====

@app.get("/api/ausleihen", response_model=list[AusleiheResponse])
async def get_ausleihen(
    nur_aktiv: bool = False,
    current_user: Mitarbeiter = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Listet alle Ausleihen auf"""
    query = db.query(Ausleihe)

    if nur_aktiv:
        query = query.filter(Ausleihe.ist_aktiv == True)

    ausleihen = query.order_by(Ausleihe.ausgeliehen_am.desc()).all()

    result = []
    for ausleihe in ausleihen:
        result.append({
            "id": ausleihe.id,
            "werkzeug_id": ausleihe.werkzeug_id,
            "mitarbeiter_id": ausleihe.mitarbeiter_id,
            "ausgeliehen_am": ausleihe.ausgeliehen_am,
            "zurueckgegeben_am": ausleihe.zurueckgegeben_am,
            "ist_aktiv": ausleihe.ist_aktiv,
            "werkzeug_name": ausleihe.werkzeug.name,
            "mitarbeiter_name": ausleihe.mitarbeiter.name
        })

    return result


# ===== MITARBEITER MANAGEMENT =====

@app.post("/api/mitarbeiter", response_model=MitarbeiterResponse)
async def create_mitarbeiter(
    mitarbeiter: MitarbeiterCreate,
    current_user: Mitarbeiter = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Erstellt einen neuen Mitarbeiter (nur Admin)"""
    if not current_user.ist_admin:
        raise HTTPException(status_code=403, detail="Keine Berechtigung")

    # Prüfe ob Benutzername bereits existiert
    existing = db.query(Mitarbeiter).filter(Mitarbeiter.benutzername == mitarbeiter.benutzername).first()
    if existing:
        raise HTTPException(status_code=400, detail="Benutzername bereits vergeben")

    new_mitarbeiter = Mitarbeiter(
        benutzername=mitarbeiter.benutzername,
        name=mitarbeiter.name,
        passwort_hash=hash_passwort(mitarbeiter.passwort),
        ist_admin=mitarbeiter.ist_admin
    )
    db.add(new_mitarbeiter)
    db.commit()
    db.refresh(new_mitarbeiter)

    return new_mitarbeiter


@app.get("/api/mitarbeiter", response_model=list[MitarbeiterResponse])
async def get_mitarbeiter(
    current_user: Mitarbeiter = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Listet alle Mitarbeiter auf (nur Admin)"""
    if not current_user.ist_admin:
        raise HTTPException(status_code=403, detail="Keine Berechtigung")

    mitarbeiter = db.query(Mitarbeiter).all()
    return mitarbeiter


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
