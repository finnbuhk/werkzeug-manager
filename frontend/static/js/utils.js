// Hilfsfunktionen für alle Seiten

// API Basis-URL
const API_BASE = '';

// Zeigt eine Nachricht an
function showMessage(message, type = 'info') {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${type}`;
    messageDiv.textContent = message;

    const container = document.querySelector('.container') || document.body;
    container.insertBefore(messageDiv, container.firstChild);

    setTimeout(() => {
        messageDiv.remove();
    }, 5000);
}

// Prüft ob Benutzer eingeloggt ist
async function checkAuth() {
    try {
        const response = await fetch(`${API_BASE}/api/me`);
        if (!response.ok) {
            window.location.href = '/';
            return null;
        }
        return await response.json();
    } catch (error) {
        window.location.href = '/';
        return null;
    }
}

// Logout
async function logout() {
    try {
        await fetch(`${API_BASE}/api/logout`, { method: 'POST' });
        window.location.href = '/';
    } catch (error) {
        console.error('Logout Fehler:', error);
    }
}

// Formatiert Datum
function formatDateTime(dateString) {
    const date = new Date(dateString);
    return date.toLocaleString('de-DE', {
        day: '2-digit',
        month: '2-digit',
        year: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
}

// Formatiert Datum (nur Datum)
function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('de-DE', {
        day: '2-digit',
        month: '2-digit',
        year: 'numeric'
    });
}

// Berechnet Zeitdifferenz in lesbarer Form
function timeSince(dateString) {
    const date = new Date(dateString);
    const now = new Date();
    const seconds = Math.floor((now - date) / 1000);

    if (seconds < 60) return 'Gerade eben';

    const minutes = Math.floor(seconds / 60);
    if (minutes < 60) return `vor ${minutes} Min.`;

    const hours = Math.floor(minutes / 60);
    if (hours < 24) return `vor ${hours} Std.`;

    const days = Math.floor(hours / 24);
    if (days < 30) return `vor ${days} Tag${days > 1 ? 'en' : ''}`;

    return formatDate(dateString);
}
