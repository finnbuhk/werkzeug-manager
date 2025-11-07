#!/bin/bash

# Werkzeug-Manager Startup Script

echo "🔧 Werkzeug-Manager wird gestartet..."

# Prüfe ob Virtual Environment existiert
if [ ! -d "venv" ]; then
    echo "Virtual Environment nicht gefunden. Erstelle venv..."
    python3 -m venv venv
    echo "✓ Virtual Environment erstellt"
fi

# Aktiviere Virtual Environment
source venv/bin/activate

# Prüfe ob Abhängigkeiten installiert sind
if [ ! -f "venv/bin/uvicorn" ]; then
    echo "Installiere Abhängigkeiten..."
    pip install -r requirements.txt
    echo "✓ Abhängigkeiten installiert"
fi

# Zeige Server-Info
echo ""
echo "=========================================="
echo "  Werkzeug-Manager Server"
echo "=========================================="
echo ""
echo "Server läuft auf:"
echo "  → http://localhost:8000"
echo ""
echo "Standard-Login:"
echo "  Benutzername: admin"
echo "  Passwort: admin123"
echo ""
echo "Drücken Sie Ctrl+C zum Beenden"
echo "=========================================="
echo ""

# Starte Server
python -m backend.main
