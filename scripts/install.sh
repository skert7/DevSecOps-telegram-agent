#!/bin/bash

set -e

echo "[+] Installing AI DevSecOps Telegram Agent"

echo "[+] Checking Python"
python3 --version

echo "[+] Creating virtual environment"
python3 -m venv env

echo "[+] Activating virtual environment"
source env/bin/activate

echo "[+] Upgrading pip"
pip install --upgrade pip

echo "[+] Installing requirements"
pip install -r requirements.txt

echo "[+] Creating .env file if it does not exist"
if [ ! -f .env ]; then
    cp .env.example .env
    echo "[!] .env file created. Edit it with your Telegram and GitLab credentials."
else
    echo "[+] .env already exists"
fi

echo "[+] Making install script executable"
chmod +x scripts/install.sh

echo "[+] Installation completed successfully"

echo ""
echo "Next steps:"
echo "1. Edit .env:"
echo "   nano .env"
echo ""
echo "2. Run the bot:"
echo "   source env/bin/activate"
echo "   python -m bot.bot"
