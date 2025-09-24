#!/usr/bin/env bash
set -euo pipefail
umask 077

APP_DIR="/opt/gesanbot/app"
VENV_DIR="/opt/gesanbot/venv"
SERVICE_PATH="/etc/systemd/system/gesanbot.service"

# ---- helpers ---------------------------------------------------------------
write_secret() {
  # usage: write_secret <dest_path> <fileVarName> <b64VarName> <plainVarName>
  # If <fileVarName> is a File variable, GitLab sets it to a path.
  local dest="$1" fileVar="$2" b64Var="$3" plainVar="$4"

  # Indirect expansion to read env by name
  local filePath="${!fileVar-}"
  local b64Val="${!b64Var-}"
  local plainVal="${!plainVar-}"

  if [[ -n "${filePath:-}" && -f "${filePath}" ]]; then
    # File variable
    sudo -u gesanbot install -m 600 "${filePath}" "${dest}"
  elif [[ -n "${b64Val:-}" ]]; then
    # Base64 variable (single line, can be masked)
    echo "${b64Val}" | base64 -d | sudo -u gesanbot tee "${dest}" >/dev/null
    sudo chmod 600 "${dest}"
  elif [[ -n "${plainVal:-}" ]]; then
    # Plain multiline variable (not masked)
    echo "${plainVal}" | sudo -u gesanbot tee "${dest}" >/dev/null
    sudo chmod 600 "${dest}"
  else
    echo "ERROR: missing ${fileVar} / ${b64Var} / ${plainVar}" >&2
    exit 1
  fi
}

# ---- sync code & deps ------------------------------------------------------
sudo mkdir -p "$APP_DIR"
sudo rsync -a --delete --exclude ".git" --exclude "__pycache__" ./ "$APP_DIR"/
sudo chown -R gesanbot:gesanbot "$APP_DIR"

# Python venv for deps (torch stays system-wide with CUDA on host)
sudo -u gesanbot bash -lc "python3 -m venv '$VENV_DIR'"
sudo -u gesanbot bash -lc "'$VENV_DIR/bin/pip' install --upgrade pip"
sudo -u gesanbot bash -lc "'$VENV_DIR/bin/pip' install -r '$APP_DIR/requirements.txt'"

# ---- TLS certs from CI/CD variables ---------------------------------------
# Prefer File variables: CERT_PEM, KEY_PEM (Type=File in GitLab)
# Or masked base64: CERT_PEM_B64, KEY_PEM_B64
# Or plain (multiline): CERT_PEM, KEY_PEM
write_secret "$APP_DIR/cert.pem" CERT_PEM CERT_PEM_B64 CERT_PEM
write_secret "$APP_DIR/key.pem"  KEY_PEM  KEY_PEM_B64  KEY_PEM

# ---- systemd unit ----------------------------------------------------------
sudo tee "$SERVICE_PATH" >/dev/null <<'UNIT'
[Unit]
Description=GESANBot WebSocket (wss://0.0.0.0:9092)
After=network-online.target

[Service]
User=gesanbot
Group=gesanbot
WorkingDirectory=/opt/gesanbot/app
Environment=PYTHONUNBUFFERED=1
ExecStart=/opt/gesanbot/venv/bin/python /opt/gesanbot/app/app.py
Restart=always
RestartSec=3

[Install]
WantedBy=multi-user.target
UNIT

sudo systemctl daemon-reload

# Free 9092 if a manual process is still running
sudo lsof -i :9092 -sTCP:LISTEN -t | xargs -r sudo kill -9 || true

sudo systemctl enable gesanbot.service
sudo systemctl restart gesanbot.service

echo "✅ Deployed. Follow logs with: sudo journalctl -u gesanbot -f"
