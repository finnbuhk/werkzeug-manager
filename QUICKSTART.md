# 🚀 Werkzeug-Manager Quickstart

## Starten

```bash
cd /home/finn/werkzeug-manager
./start.sh
```

Öffne: **http://localhost:8000**

Login: `admin` / `admin123`

## Stoppen

```bash
pkill -f "uvicorn backend.main:app"
```

## Nutzung

1. **Admin**: Werkzeuge und Mitarbeiter anlegen
2. **QR-Codes**: Alle QR-Codes anzeigen und drucken
3. **Scanner**: QR-Code manuell eingeben (Kamera funktioniert nicht auf MacBook + Linux)
4. **Dashboard**: Übersicht über alle Werkzeuge

## Wichtig für MacBook Pro + Linux

- ✅ Manuelle QR-Code-Eingabe funktioniert perfekt
- ✅ QR-Codes vom Bildschirm mit Smartphone scannen
- ❌ Laptop-Kamera wird nicht unterstützt (FaceTime unter Linux)

## Datenbank-Backup

```bash
cp database/werkzeug.db database/werkzeug_backup_$(date +%Y%m%d).db
```

## Erste Schritte

1. Login als Admin
2. **Admin** → Werkzeuge anlegen (z.B. "Bohrmaschine", "Hammer", "Schraubenzieher")
3. **Admin** → Mitarbeiter anlegen
4. **QR-Codes** → Alle drucken oder vom Bildschirm scannen
5. **Scanner** → QR-Code manuell eingeben zum Testen

Fertig! 🎉
