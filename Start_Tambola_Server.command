#!/bin/bash
# ============================================================
# Tambola Live Pro - One-Click Launcher for macOS
# Double-click this file in Finder to launch the game server!
# ============================================================
cd "$(dirname "$0")"

echo "============================================================"
echo " 🎲 TAMBOLA LIVE PRO MULTIPLAYER SERVER"
echo "============================================================"
echo ""

# Free port 8888 if already occupied
PORT_PID=$(lsof -ti :8888)
if [ -n "$PORT_PID" ]; then
  echo "Reclaiming port 8888 (stopping previous process $PORT_PID)..."
  kill -9 $PORT_PID 2>/dev/null
  sleep 1
fi

# Automatically open Safari to http://localhost:8888
(sleep 1.2 && open "http://localhost:8888") &

echo "Starting server on port 8888..."
echo "Keep this Terminal window open while playing!"
echo "Press Ctrl+C when finished to stop the server."
echo ""

python3 server.py
