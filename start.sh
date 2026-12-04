#!/bin/bash
# ============================================================
# Tambola Live Pro - Launch Script
# ============================================================
cd "$(dirname "$0")"

echo "============================================================"
echo " 🎲 STARTING TAMBOLA LIVE PRO SERVER"
echo "============================================================"

# Check if port 8888 is in use
PID=$(lsof -ti :8888)
if [ -n "$PID" ]; then
  echo "Freeing port 8888 (killing process $PID)..."
  kill -9 $PID 2>/dev/null
  sleep 1
fi

# Open Safari in the background after 1 second
(sleep 1.2 && open -a "Safari" "http://localhost:8888") &

# Start python server
python3 server.py
