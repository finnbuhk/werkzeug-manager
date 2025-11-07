# Projekt-Informationen für Claude Code

## Projekt-Übersicht

**Name**: Werkzeug-Manager
**Typ**: Web-Anwendung für Werkzeugverwaltung mit QR-Codes
**Standort**: `/home/finn/werkzeug-manager`
**Status**: Fertiggestellt und funktionsfähig

## Technologie-Stack

- **Backend**: Python 3.13, FastAPI, SQLAlchemy, SQLite
- **Frontend**: Vanilla HTML/CSS/JavaScript
- **QR-Code**: html5-qrcode Library, Python qrcode Library
- **Auth**: JWT-Tokens mit bcrypt

## Start-Kommando

```bash
cd /home/finn/werkzeug-manager
./start.sh
```

Oder manuell:
```bash
cd /home/finn/werkzeug-manager
PYTHONPATH=/home/finn/werkzeug-manager/backend venv/bin/uvicorn backend.main:app --host 0.0.0.0 --port 8000
```

## Hardware-Besonderheiten

**System**: MacBook Pro mit Linux Arch
**Problem**: FaceTime-Kamera wird nicht unterstützt
**Lösung**: Manuelle QR-Code-Eingabe implementiert

## Wichtige Dateien

- `backend/main.py` - Haupt-API mit allen Endpoints
- `backend/database.py` - SQLAlchemy Modelle (Mitarbeiter, Werkzeug, Ausleihe)
- `backend/auth.py` - JWT + bcrypt Authentifizierung
- `frontend/templates/scanner.html` - Scanner mit manueller Eingabe
- `frontend/templates/qrcodes.html` - QR-Code-Übersicht zum Drucken
- `database/werkzeug.db` - SQLite Datenbank (wird automatisch erstellt)

## Standard-Zugangsdaten

- **Benutzername**: admin
- **Passwort**: admin123
- Wird beim ersten Start automatisch angelegt

## Features

1. **Dashboard** - Übersicht aller Werkzeuge und deren Status
2. **Scanner** - QR-Code manuell eingeben (Kamera funktioniert nicht)
3. **QR-Codes** - Alle QR-Codes anzeigen/drucken/herunterladen
4. **Admin** - Werkzeuge und Mitarbeiter verwalten

## Workflow

1. Admin legt Werkzeuge an → QR-Code wird automatisch generiert
2. QR-Codes werden gedruckt oder vom Bildschirm gescannt
3. Mitarbeiter geben QR-Code manuell ein oder scannen mit Smartphone
4. System tracked Ausleihen/Rückgaben automatisch

## Bekannte Einschränkungen

- Kamera-Scan funktioniert nicht auf diesem MacBook (Hardware-Limitation)
- Manuelle Eingabe ist implementiert und funktioniert einwandfrei
- Scanner mit Smartphone vom Bildschirm funktioniert perfekt

## Nächste mögliche Erweiterungen

- HTTPS für Netzwerk-Zugriff (dann funktioniert Kamera auf Smartphones)
- Barcode-Scanner-Support
- E-Mail-Benachrichtigungen bei überfälligen Rückgaben
- Export von Ausleihen als CSV/Excel
- Kategorien für Werkzeuge
- Standort-Verwaltung (wenn mehrere Standorte)

## Deployment-Hinweise

- Für Netzwerk-Zugriff: Server-IP statt localhost verwenden
- Für Smartphone-Zugriff im Netzwerk: HTTPS erforderlich für Kamera
- Ohne HTTPS: Manuelle Eingabe oder QR-Codes vom Bildschirm scannen

## Backup

Datenbank sichern:
```bash
cp database/werkzeug.db database/werkzeug_backup_$(date +%Y%m%d).db
```

## Port

Standard: 8000
Änderbar in: `start.sh` oder beim manuellen Start
