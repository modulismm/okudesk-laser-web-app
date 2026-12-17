#!/bin/bash
# Script de démarrage rapide pour le backend API (développement)

echo "🚀 Démarrage OKU Desk Backend API"
echo ""

cd "$(dirname "$0")/backend"

PYTHON_CMD="python3"

# Vérifier si venv existe
if [ ! -d "venv" ]; then
    echo "📦 Création de l'environnement virtuel avec $PYTHON_CMD..."
    $PYTHON_CMD -m venv venv
fi

# Activer venv
echo "🔌 Activation de l'environnement virtuel..."
source venv/bin/activate

# Installer les dépendances
echo "📥 Installation des dépendances..."
pip install -q --upgrade pip
pip install -q -r requirements.txt || exit 1

# Démarrer le serveur
echo ""
echo "✅ Démarrage du serveur API..."
echo "   Frontend: http://localhost:${PORT:-8000}/"
echo "   API: http://localhost:${PORT:-8000}"
echo "   Note: sur macOS, si le port 5000 est pris par AirPlay, definir PORT=5001"
echo ""
python app.py
