# 🔧 Werkzeug-Manager

Ein webbasiertes Tool zur Verwaltung von Werkzeugen mittels QR-Code-Scanning. Mitarbeiter können durch Scannen von QR-Codes oder manuelle Eingabe Werkzeuge ausleihen und zurückgeben. Das System bietet einen vollständigen Überblick über verfügbare und ausgeliehene Werkzeuge.

## 🚀 Schnellstart

```bash
cd /home/finn/werkzeug-manager
./start.sh
```

Dann öffnen Sie: **http://localhost:8000**

**Standard-Login:**
- Benutzername: `admin`
- Passwort: `admin123`

## ✨ Features

- **QR-Code Scanner**: Werkzeuge per Smartphone-Kamera ausleihen/zurückgeben
- **Manuelle Eingabe**: QR-Code abtippen (perfekt für MacBook unter Linux)
- **QR-Code-Übersicht**: Alle QR-Codes auf einen Blick anzeigen und drucken
- **Echtzeit-Übersicht**: Sehen Sie auf einen Blick, welche Werkzeuge verfügbar sind
- **Mitarbeiter-Verwaltung**: Benutzer-Login mit individuellen Accounts
- **Admin-Bereich**: Verwaltung von Werkzeugen und Mitarbeitern
- **Ausleihen-Historie**: Vollständige Nachverfolgung aller Ausleihen
- **QR-Code-Generierung**: Automatische Erstellung von QR-Codes für neue Werkzeuge
- **Responsive Design**: Funktioniert auf Desktop, Tablet und Smartphone

## 📱 Nutzung (3 Möglichkeiten)

### 1. Manuelle QR-Code-Eingabe (Empfohlen für MacBook unter Linux)
- Gehen Sie zu **Scanner** → Scrollen Sie zu "Alternative: QR-Code manuell eingeben"
- Geben Sie den QR-Code ein (z.B. `TOOL-ABC12345`) und drücken Sie Enter
- ✅ Funktioniert ohne Kamera-Treiber

### 2. Smartphone vom Bildschirm scannen (Am praktischsten!)
- Öffnen Sie auf Ihrem Laptop: **QR-Codes**-Seite
- Scannen Sie die QR-Codes mit Ihrem Smartphone direkt vom Bildschirm
- Ihr Smartphone öffnet die Scanner-Seite automatisch

### 3. QR-Codes ausdrucken und scannen
- Gehen Sie zu **QR-Codes** → "Alle drucken"
- Befestigen Sie die QR-Codes an den Werkzeugen
- Scannen Sie mit dem Smartphone oder nutzen Sie manuelle Eingabe

## Technologie-Stack

### Backend
- **FastAPI**: Modernes, schnelles Python-Web-Framework
- **SQLAlchemy**: SQL-Datenbank-ORM
- **SQLite**: Eingebettete Datenbank (einfach zu deployen)
- **JWT**: Sichere Token-basierte Authentifizierung
- **QRCode**: Python-Library zur QR-Code-Generierung

### Frontend
- **Vanilla JavaScript**: Keine Framework-Abhängigkeiten
- **HTML5 QR-Code Scanner**: Kamera-basiertes QR-Code-Scanning
- **Responsives CSS**: Modernes, benutzerfreundliches Design

## Installation

> **💻 Windows 11 Benutzer:** Siehe [WINDOWS_SETUP.md](WINDOWS_SETUP.md) für eine detaillierte Windows-Installationsanleitung!

### Voraussetzungen
- Python 3.8 oder höher
- pip (Python Package Manager)

### Setup-Schritte (Linux/Mac)

1. **Repository klonen oder Dateien herunterladen**
   ```bash
   git clone https://github.com/IHR-USERNAME/werkzeug-manager.git
   cd werkzeug-manager
   ```

2. **Python Virtual Environment erstellen (empfohlen)**
   ```bash
   python -m venv venv

   # Linux/Mac
   source venv/bin/activate

   # Windows
   venv\Scripts\activate
   ```

3. **Abhängigkeiten installieren**
   ```bash
   pip install -r requirements.txt
   ```

4. **Server starten**
   ```bash
   python -m backend.main
   ```

   Alternative:
   ```bash
   uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
   ```

5. **Anwendung öffnen**
   - Öffnen Sie Ihren Browser und navigieren Sie zu: `http://localhost:8000`
   - Standard-Admin-Login:
     - Benutzername: `admin`
     - Passwort: `admin123`

## Erste Schritte

### 1. Als Admin anmelden
Melden Sie sich mit den Standard-Admin-Zugangsdaten an (siehe oben).

**WICHTIG**: Ändern Sie das Admin-Passwort nach der ersten Anmeldung!

### 2. Mitarbeiter anlegen
- Navigieren Sie zum **Admin-Bereich**
- Scrollen Sie zu "Neuen Mitarbeiter anlegen"
- Geben Sie Benutzername, Name und Passwort ein
- Klicken Sie auf "Mitarbeiter anlegen"

### 3. Werkzeuge anlegen
- Im **Admin-Bereich**: "Neues Werkzeug anlegen"
- Geben Sie Name und optional eine Beschreibung ein
- Das System generiert automatisch einen eindeutigen QR-Code
- Klicken Sie auf "Werkzeug anlegen"

### 4. QR-Codes drucken
- In der Werkzeug-Verwaltung klicken Sie auf **"QR-Code"** beim entsprechenden Werkzeug
- Rechtsklick auf das Bild → "Bild speichern unter"
- Drucken Sie den QR-Code aus und befestigen Sie ihn am Werkzeug

### 5. Werkzeuge ausleihen/zurückgeben
- Mitarbeiter melden sich an
- Navigieren zu **Scanner**
- Klicken auf "Scanner starten" und Kamera-Zugriff erlauben
- QR-Code des Werkzeugs scannen
  - **Erster Scan**: Werkzeug wird ausgeliehen
  - **Zweiter Scan**: Werkzeug wird zurückgegeben

## Projektstruktur

```
werkzeug-manager/
├── backend/
│   ├── main.py           # FastAPI Hauptanwendung
│   ├── database.py       # Datenbank-Modelle
│   ├── schemas.py        # Pydantic Schemas
│   └── auth.py           # Authentifizierung
├── frontend/
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   └── js/
│   │       └── utils.js
│   └── templates/
│       ├── login.html
│       ├── dashboard.html
│       ├── scanner.html
│       └── admin.html
├── database/
│   └── werkzeug.db       # SQLite Datenbank (wird automatisch erstellt)
├── requirements.txt
└── README.md
```

## API-Endpunkte

### Authentifizierung
- `POST /api/login` - Login
- `POST /api/logout` - Logout
- `GET /api/me` - Aktuelle Benutzer-Info

### Werkzeuge
- `GET /api/werkzeuge` - Alle Werkzeuge auflisten
- `POST /api/werkzeuge` - Neues Werkzeug erstellen (Admin)
- `DELETE /api/werkzeuge/{id}` - Werkzeug löschen (Admin)
- `GET /api/werkzeuge/{id}/qrcode` - QR-Code als Bild

### QR-Code Scanning
- `POST /api/scan` - QR-Code scannen (Ausleihe/Rückgabe)

### Ausleihen
- `GET /api/ausleihen` - Ausleihen-Historie
- `GET /api/ausleihen?nur_aktiv=true` - Nur aktive Ausleihen

### Mitarbeiter (Admin)
- `GET /api/mitarbeiter` - Alle Mitarbeiter auflisten
- `POST /api/mitarbeiter` - Neuen Mitarbeiter erstellen

## Deployment

### Lokal im Firmennetzwerk

1. **Server auf Unternehmensrechner starten**
   ```bash
   uvicorn backend.main:app --host 0.0.0.0 --port 8000
   ```

2. **Zugriff im Netzwerk**
   - Finden Sie die IP-Adresse des Servers: `ipconfig` (Windows) oder `ip addr` (Linux)
   - Mitarbeiter können zugreifen über: `http://<SERVER-IP>:8000`

### Als Service (Linux)

Erstellen Sie eine systemd-Service-Datei `/etc/systemd/system/werkzeug-manager.service`:

```ini
[Unit]
Description=Werkzeug-Manager
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/pfad/zu/werkzeug-manager
Environment="PATH=/pfad/zu/werkzeug-manager/venv/bin"
ExecStart=/pfad/zu/werkzeug-manager/venv/bin/uvicorn backend.main:app --host 0.0.0.0 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
```

Aktivieren und starten:
```bash
sudo systemctl enable werkzeug-manager
sudo systemctl start werkzeug-manager
```

### Cloud-Deployment (Vercel, Railway, etc.)

Die Anwendung kann auch in der Cloud gehostet werden. Für Produktiv-Umgebungen empfehlen wir:
- PostgreSQL statt SQLite
- Umgebungsvariablen für Secrets
- HTTPS-Verbindung
- Backup-Strategie für die Datenbank

## Sicherheitshinweise

1. **Ändern Sie den SECRET_KEY** in `backend/auth.py` für Produktiv-Umgebungen
2. **Ändern Sie das Admin-Passwort** nach der ersten Installation
3. **Verwenden Sie HTTPS** wenn die Anwendung über das Internet erreichbar ist
4. **Backup der Datenbank**: Sichern Sie regelmäßig `database/werkzeug.db`

## Häufige Probleme

### Kamera funktioniert nicht
- **HTTPS erforderlich**: Moderne Browser erlauben Kamera-Zugriff nur über HTTPS oder localhost
- **Berechtigungen**: Stellen Sie sicher, dass Kamera-Zugriff im Browser erlaubt ist

### Port bereits in Verwendung
```bash
# Verwenden Sie einen anderen Port
uvicorn backend.main:app --host 0.0.0.0 --port 8080
```

### Datenbank-Fehler
- Löschen Sie `database/werkzeug.db` und starten Sie den Server neu (alle Daten gehen verloren!)
- Die Datenbank wird automatisch neu erstellt

## Lizenz

Dieses Projekt steht unter der MIT-Lizenz - Sie können es frei verwenden und anpassen.

## 🔄 Server neu starten

Wenn Sie den Server neu starten möchten:

```bash
# Prozess finden und beenden
pkill -f "uvicorn backend.main:app"

# Oder mit dem Start-Script neu starten
cd /home/finn/werkzeug-manager
./start.sh
```

## 🎯 Wichtige Hinweise für MacBook Pro unter Linux

- **Kamera funktioniert nicht**: Das ist normal! Die FaceTime-Kamera wird unter Linux oft nicht unterstützt
- **Nutzen Sie die manuelle Eingabe**: Geben Sie QR-Codes einfach ein
- **Oder nutzen Sie Ihr Smartphone**: Scannen Sie die QR-Codes vom Bildschirm

## 📝 Erste Schritte nach dem Start

1. **Öffnen Sie**: http://localhost:8000
2. **Login mit**: admin / admin123
3. **Gehen Sie zu Admin** und:
   - Ändern Sie das Admin-Passwort (wichtig!)
   - Legen Sie Werkzeuge an
   - Erstellen Sie Mitarbeiter-Accounts
4. **Gehen Sie zu QR-Codes** und:
   - Drucken Sie die QR-Codes aus
   - Oder scannen Sie sie direkt vom Bildschirm
5. **Gehen Sie zu Scanner** und:
   - Testen Sie die manuelle Eingabe

## 🗂️ Projekt-Struktur

```
werkzeug-manager/
├── backend/                 # Python Backend
│   ├── main.py             # FastAPI Hauptanwendung
│   ├── database.py         # Datenbank-Modelle
│   ├── schemas.py          # Pydantic Schemas
│   └── auth.py             # Authentifizierung
├── frontend/               # HTML/CSS/JS Frontend
│   ├── static/
│   │   ├── css/style.css
│   │   └── js/utils.js
│   └── templates/          # HTML-Seiten
│       ├── login.html
│       ├── dashboard.html
│       ├── scanner.html
│       ├── qrcodes.html
│       └── admin.html
├── database/               # SQLite Datenbank
│   └── werkzeug.db        # (wird automatisch erstellt)
├── venv/                  # Python Virtual Environment
├── requirements.txt       # Python Dependencies
├── start.sh              # Linux Start-Script
├── start.bat             # Windows Start-Script
└── README.md             # Diese Datei
```

## 💾 Daten-Backup

Ihre Daten sind gespeichert in: `database/werkzeug.db`

Backup erstellen:
```bash
cp database/werkzeug.db database/werkzeug_backup_$(date +%Y%m%d).db
```

## Support

Bei Fragen oder Problemen erstellen Sie bitte ein Issue im Repository oder kontaktieren Sie den Entwickler.
