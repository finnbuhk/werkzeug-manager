@echo off
REM Werkzeug-Manager Startup Script für Windows

echo 🔧 Werkzeug-Manager wird gestartet...

REM Prüfe ob Virtual Environment existiert
if not exist "venv\" (
    echo Virtual Environment nicht gefunden. Erstelle venv...
    python -m venv venv
    echo ✓ Virtual Environment erstellt
)

REM Aktiviere Virtual Environment
call venv\Scripts\activate.bat

REM Prüfe ob Abhängigkeiten installiert sind
if not exist "venv\Scripts\uvicorn.exe" (
    echo Installiere Abhängigkeiten...
    pip install -r requirements.txt
    echo ✓ Abhängigkeiten installiert
)

REM Zeige Server-Info
echo.
echo ==========================================
echo   Werkzeug-Manager Server
echo ==========================================
echo.
echo Server läuft auf:
echo   → http://localhost:8000
echo.
echo Standard-Login:
echo   Benutzername: admin
echo   Passwort: admin123
echo.
echo Drücken Sie Ctrl+C zum Beenden
echo ==========================================
echo.

REM Starte Server
python -m backend.main

pause
