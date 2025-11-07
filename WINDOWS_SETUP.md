# Windows 11 Installation - Werkzeug-Manager

Diese Anleitung führt Sie durch die Installation des Werkzeug-Managers auf einem Windows 11 System.

## Voraussetzungen

- Windows 11
- Python 3.8 oder höher
- Git (optional, für das Klonen des Repositories)

## Installation

### Schritt 1: Python installieren

1. **Python herunterladen:**
   - Besuchen Sie https://www.python.org/downloads/
   - Laden Sie Python 3.11 oder höher herunter

2. **Python installieren:**
   - Starten Sie den Installer
   - ✅ **WICHTIG:** Aktivieren Sie "Add Python to PATH"
   - Klicken Sie auf "Install Now"

3. **Installation überprüfen:**
   ```cmd
   python --version
   pip --version
   ```

### Schritt 2: Projekt herunterladen

**Option A: Mit Git (empfohlen)**
```cmd
git clone https://github.com/DEIN-USERNAME/werkzeug-manager.git
cd werkzeug-manager
```

**Option B: ZIP-Download**
1. Laden Sie das Projekt als ZIP herunter
2. Entpacken Sie es in einen Ordner (z.B. `C:\werkzeug-manager`)
3. Öffnen Sie die Eingabeaufforderung (cmd) oder PowerShell
4. Navigieren Sie zum Ordner:
   ```cmd
   cd C:\werkzeug-manager
   ```

### Schritt 3: Virtuelle Umgebung erstellen

```cmd
python -m venv venv
```

### Schritt 4: Virtuelle Umgebung aktivieren

```cmd
venv\Scripts\activate
```

Sie sollten nun `(venv)` vor Ihrer Eingabeaufforderung sehen.

### Schritt 5: Abhängigkeiten installieren

```cmd
pip install -r requirements.txt
```

### Schritt 6: Server starten

**Option A: Mit dem Start-Script (einfach)**
```cmd
start.bat
```

**Option B: Manuell**
```cmd
python -m backend.main
```

**Option C: Mit uvicorn (für Produktivbetrieb)**
```cmd
set PYTHONPATH=%CD%\backend
venv\Scripts\uvicorn backend.main:app --host 0.0.0.0 --port 8000
```

### Schritt 7: Anwendung öffnen

1. Öffnen Sie Ihren Browser
2. Navigieren Sie zu: **http://localhost:8000**
3. Melden Sie sich an mit:
   - Benutzername: `admin`
   - Passwort: `admin123`

## Netzwerkzugriff einrichten

Um von anderen Geräten im Netzwerk zuzugreifen:

### 1. Windows Firewall konfigurieren

```powershell
# PowerShell als Administrator ausführen
New-NetFirewallRule -DisplayName "Werkzeug-Manager" -Direction Inbound -LocalPort 8000 -Protocol TCP -Action Allow
```

### 2. IP-Adresse herausfinden

```cmd
ipconfig
```

Suchen Sie nach Ihrer IPv4-Adresse (z.B. `192.168.178.159`)

### 3. Von anderen Geräten zugreifen

Öffnen Sie auf Smartphone/Tablet: `http://IHRE-IP:8000`

## Häufige Probleme

### Python nicht gefunden
- Stellen Sie sicher, dass "Add Python to PATH" während der Installation aktiviert war
- Neustart des Computers nach Python-Installation

### Port bereits verwendet
```cmd
# Anderen Port verwenden
set PYTHONPATH=%CD%\backend
venv\Scripts\uvicorn backend.main:app --host 0.0.0.0 --port 8080
```

### Module nicht gefunden
```cmd
# Virtuelle Umgebung aktiviert?
venv\Scripts\activate

# Abhängigkeiten neu installieren
pip install -r requirements.txt
```

### Firewall blockiert Zugriff
- Windows Defender Firewall öffnen
- "Eine App durch die Firewall zulassen" auswählen
- Python bzw. den Port 8000 freigeben

## Server als Windows-Dienst einrichten (Optional)

Für permanenten Betrieb können Sie NSSM (Non-Sucking Service Manager) verwenden:

1. **NSSM herunterladen:** https://nssm.cc/download
2. **Dienst installieren:**
   ```cmd
   nssm install WerkzeugManager "C:\werkzeug-manager\venv\Scripts\uvicorn.exe" "backend.main:app --host 0.0.0.0 --port 8000"
   nssm set WerkzeugManager AppDirectory "C:\werkzeug-manager"
   nssm set WerkzeugManager AppEnvironmentExtra "PYTHONPATH=C:\werkzeug-manager\backend"
   nssm start WerkzeugManager
   ```

## Server stoppen

**Wenn mit start.bat gestartet:**
- Schließen Sie das Eingabeaufforderungsfenster
- Oder drücken Sie `Ctrl+C`

**Im Task-Manager:**
- Task-Manager öffnen (Ctrl+Shift+Esc)
- Nach "Python" oder "uvicorn" suchen
- Prozess beenden

## Updates installieren

```cmd
cd C:\werkzeug-manager
git pull
venv\Scripts\activate
pip install -r requirements.txt --upgrade
```

## Datenbank sichern

Ihre Daten befinden sich in: `database\werkzeug.db`

**Backup erstellen:**
```cmd
copy database\werkzeug.db database\werkzeug_backup_%date:~-4,4%%date:~-10,2%%date:~-7,2%.db
```

## Deinstallation

1. Server stoppen
2. Ordner `C:\werkzeug-manager` löschen
3. Python behalten oder auch deinstallieren (Systemsteuerung → Programme)

## Support

Bei Problemen:
- Überprüfen Sie die Logs im Terminal/Eingabeaufforderung
- Stellen Sie sicher, dass Python 3.8+ installiert ist
- Prüfen Sie die Firewall-Einstellungen
- Erstellen Sie ein Issue auf GitHub

## Erste Schritte nach der Installation

1. ✅ Server starten und http://localhost:8000 öffnen
2. ✅ Mit admin/admin123 anmelden
3. ⚠️ **Admin-Passwort ändern** (im Admin-Bereich)
4. ➕ Werkzeuge anlegen
5. ➕ Mitarbeiter-Accounts erstellen
6. 📱 QR-Codes drucken oder vom Bildschirm scannen

---

**Viel Erfolg mit dem Werkzeug-Manager! 🔧**
