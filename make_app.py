import os
import sys

def get_css():
    return """
:root {
  --font-sans: -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  --bg-body: #f8fafc;
  --bg-card: #ffffff;
  --bg-elevated: #f1f5f9;
  --bg-highlight: #e0e7ff;
  --border: #e2e8f0;
  --border-focus: #6366f1;
  --text-primary: #0f172a;
  --text-secondary: #475569;
  --text-muted: #94a3b8;
  --brand: #4f46e5;
  --brand-hover: #4338ca;
  --accent: #06b6d4;
  --success: #10b981;
  --success-bg: #ecfdf5;
  --warning: #f59e0b;
  --warning-bg: #fffbeb;
  --danger: #ef4444;
  --danger-bg: #fef2f2;
  --gold: #d97706;
  --gold-bg: #fef3c7;
  --shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.08), 0 2px 4px -1px rgba(0, 0, 0, 0.04);
  --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
  --radius-sm: 8px;
  --radius-md: 12px;
  --radius-lg: 16px;
  --radius-xl: 24px;
}

[data-theme="dark"] {
  --bg-body: #0b1120;
  --bg-card: #1e293b;
  --bg-elevated: #334155;
  --bg-highlight: #312e81;
  --border: #334155;
  --border-focus: #818cf8;
  --text-primary: #f8fafc;
  --text-secondary: #cbd5e1;
  --text-muted: #64748b;
  --brand: #6366f1;
  --brand-hover: #4f46e5;
  --accent: #22d3ee;
  --success: #34d399;
  --success-bg: rgba(16, 185, 129, 0.15);
  --warning: #fbbf24;
  --warning-bg: rgba(245, 158, 11, 0.15);
  --danger: #f87171;
  --danger-bg: rgba(239, 68, 68, 0.15);
  --gold: #f59e0b;
  --gold-bg: rgba(245, 158, 11, 0.2);
  --shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.4);
  --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.5);
}

* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
  -webkit-tap-highlight-color: transparent;
}

body {
  font-family: var(--font-sans);
  background-color: var(--bg-body);
  color: var(--text-primary);
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  line-height: 1.5;
  -webkit-font-smoothing: antialiased;
}

/* Header & Top Bar */
.navbar {
  background: var(--bg-card);
  border-bottom: 1px solid var(--border);
  padding: 12px 20px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  position: sticky;
  top: 0;
  z-index: 50;
  box-shadow: var(--shadow);
}

.nav-brand {
  display: flex;
  align-items: center;
  gap: 10px;
  font-weight: 800;
  font-size: 1.2rem;
  color: var(--brand);
  text-decoration: none;
}

.brand-badge {
  background: linear-gradient(135deg, #6366f1, #ec4899);
  color: #fff;
  font-size: 0.7rem;
  font-weight: 700;
  padding: 3px 8px;
  border-radius: 9999px;
  letter-spacing: 0.5px;
  text-transform: uppercase;
}

.nav-controls {
  display: flex;
  align-items: center;
  gap: 10px;
}

.btn-icon {
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  color: var(--text-primary);
  border-radius: var(--radius-sm);
  padding: 8px 12px;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 0.85rem;
  font-weight: 600;
  transition: all 0.2s ease;
}

.btn-icon:hover {
  background: var(--bg-highlight);
  border-color: var(--border-focus);
}

/* Status Chips */
.status-chip {
  padding: 4px 10px;
  border-radius: 9999px;
  font-size: 0.75rem;
  font-weight: 700;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.status-chip.lobby { background: var(--warning-bg); color: var(--warning); border: 1px solid var(--warning); }
.status-chip.running { background: var(--success-bg); color: var(--success); border: 1px solid var(--success); animation: pulse 2s infinite; }
.status-chip.paused { background: var(--gold-bg); color: var(--gold); border: 1px solid var(--gold); }
.status-chip.ended { background: var(--danger-bg); color: var(--danger); border: 1px solid var(--danger); }

@keyframes pulse {
  0%, 100% { opacity: 1; transform: scale(1); }
  50% { opacity: 0.85; transform: scale(1.02); }
}

/* Main Container */
.container {
  width: 100%;
  max-width: 1320px;
  margin: 0 auto;
  padding: 16px;
  flex: 1;
}

/* Screen Transitions */
.screen {
  display: none;
}
.screen.active {
  display: block;
}

/* Welcome Screen */
.welcome-card {
  max-width: 680px;
  margin: 30px auto;
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: var(--radius-xl);
  padding: 32px;
  box-shadow: var(--shadow-lg);
  text-align: center;
}

.welcome-hero-icon {
  font-size: 4rem;
  margin-bottom: 12px;
  display: inline-block;
  animation: bounce 2s infinite;
}

@keyframes bounce {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-8px); }
}

.welcome-tabs {
  display: flex;
  background: var(--bg-elevated);
  padding: 4px;
  border-radius: var(--radius-md);
  margin: 24px 0;
}

.welcome-tab {
  flex: 1;
  padding: 10px;
  border: none;
  background: transparent;
  color: var(--text-secondary);
  font-weight: 700;
  font-size: 0.95rem;
  border-radius: var(--radius-sm);
  cursor: pointer;
  transition: all 0.2s;
}

.welcome-tab.active {
  background: var(--bg-card);
  color: var(--brand);
  box-shadow: var(--shadow);
}

.form-group {
  margin-bottom: 18px;
  text-align: left;
}

.form-label {
  display: block;
  font-size: 0.85rem;
  font-weight: 700;
  color: var(--text-secondary);
  margin-bottom: 6px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.form-input {
  width: 100%;
  padding: 12px 16px;
  font-size: 1rem;
  font-family: inherit;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border);
  background: var(--bg-body);
  color: var(--text-primary);
  outline: none;
  transition: border-color 0.2s, box-shadow 0.2s;
}

.form-input:focus {
  border-color: var(--border-focus);
  box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.2);
}

.btn-primary {
  width: 100%;
  padding: 14px 20px;
  font-size: 1.05rem;
  font-weight: 700;
  font-family: inherit;
  color: #ffffff;
  background: linear-gradient(135deg, #4f46e5, #6366f1);
  border: none;
  border-radius: var(--radius-md);
  cursor: pointer;
  box-shadow: 0 4px 12px rgba(79, 70, 229, 0.3);
  transition: transform 0.15s, box-shadow 0.15s;
}

.btn-primary:hover {
  transform: translateY(-1px);
  box-shadow: 0 6px 16px rgba(79, 70, 229, 0.4);
}

.btn-primary:active {
  transform: translateY(1px);
}

.btn-secondary {
  padding: 10px 16px;
  font-size: 0.9rem;
  font-weight: 600;
  color: var(--text-primary);
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  cursor: pointer;
  transition: all 0.2s;
}

.btn-secondary:hover {
  background: var(--bg-highlight);
  border-color: var(--border-focus);
}

.btn-success {
  background: linear-gradient(135deg, #10b981, #059669);
  color: #fff;
  border: none;
  border-radius: var(--radius-sm);
  padding: 8px 14px;
  font-weight: 700;
  cursor: pointer;
  box-shadow: 0 2px 8px rgba(16, 185, 129, 0.25);
}

.btn-danger {
  background: linear-gradient(135deg, #ef4444, #dc2626);
  color: #fff;
  border: none;
  border-radius: var(--radius-sm);
  padding: 8px 14px;
  font-weight: 700;
  cursor: pointer;
  box-shadow: 0 2px 8px rgba(239, 68, 68, 0.25);
}

/* Organiser Layout Grid */
.org-grid {
  display: grid;
  grid-template-columns: 340px 1fr;
  gap: 20px;
}

@media (max-width: 980px) {
  .org-grid {
    grid-template-columns: 1fr;
  }
}

.card {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  padding: 20px;
  box-shadow: var(--shadow);
  margin-bottom: 20px;
}

.card-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 16px;
  padding-bottom: 12px;
  border-bottom: 1px solid var(--border);
}

.card-title {
  font-size: 1.1rem;
  font-weight: 700;
  color: var(--text-primary);
  display: flex;
  align-items: center;
  gap: 8px;
}

/* Caller Ball */
.caller-station {
  text-align: center;
  padding: 16px 0;
}

.ball-wrapper {
  position: relative;
  width: 140px;
  height: 140px;
  margin: 0 auto 16px;
}

.ball-sphere {
  width: 140px;
  height: 140px;
  border-radius: 50%;
  background: radial-gradient(circle at 35% 30%, #ff5252, #d32f2f, #8b0000);
  box-shadow: inset -10px -10px 20px rgba(0,0,0,0.5), inset 10px 10px 20px rgba(255,255,255,0.4), 0 12px 24px rgba(211, 47, 47, 0.4);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  color: #ffffff;
  font-family: "Impact", "Arial Black", sans-serif;
  transition: all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
}

.ball-sphere.pop {
  animation: popBall 0.5s ease;
}

@keyframes popBall {
  0% { transform: scale(0.6) rotate(-20deg); }
  60% { transform: scale(1.15) rotate(10deg); }
  100% { transform: scale(1) rotate(0deg); }
}

.ball-number {
  font-size: 4rem;
  line-height: 1;
  font-weight: 900;
  text-shadow: 0 2px 4px rgba(0,0,0,0.6);
}

.ball-slang {
  font-size: 1.05rem;
  font-weight: 700;
  font-style: italic;
  color: var(--gold);
  min-height: 28px;
  margin-top: 8px;
}

.caller-actions {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-top: 14px;
}

.btn-draw {
  padding: 14px;
  font-size: 1.15rem;
  font-weight: 800;
  color: #fff;
  background: linear-gradient(135deg, #10b981, #059669);
  border: none;
  border-radius: var(--radius-md);
  cursor: pointer;
  box-shadow: 0 4px 12px rgba(16, 185, 129, 0.3);
  transition: all 0.15s;
}

.btn-draw:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 6px 16px rgba(16, 185, 129, 0.4);
}

.btn-draw:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.auto-draw-box {
  background: var(--bg-elevated);
  padding: 12px;
  border-radius: var(--radius-md);
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 0.85rem;
  font-weight: 600;
}

/* Recent Numbers Strip */
.recent-strip {
  display: flex;
  gap: 8px;
  justify-content: center;
  margin-top: 12px;
}

.recent-ball {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 800;
  font-size: 0.95rem;
  color: var(--text-primary);
  box-shadow: var(--shadow);
}

.recent-ball:first-child {
  background: var(--gold-bg);
  border-color: var(--gold);
  color: var(--gold);
  transform: scale(1.08);
}

/* Master 90 Grid */
.master-grid {
  display: grid;
  grid-template-columns: repeat(10, 1fr);
  gap: 6px;
}

.master-cell {
  aspect-ratio: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 1px solid var(--border);
  background: var(--bg-body);
  border-radius: var(--radius-sm);
  font-weight: 700;
  font-size: 0.95rem;
  color: var(--text-muted);
  user-select: none;
  transition: all 0.2s;
  position: relative;
}

.master-cell.drawn {
  background: linear-gradient(135deg, #10b981, #059669);
  color: #ffffff;
  border-color: #059669;
  box-shadow: 0 2px 8px rgba(16, 185, 129, 0.3);
  font-weight: 800;
  transform: scale(1.03);
  z-index: 2;
}

.master-cell.drawn.latest {
  background: linear-gradient(135deg, #ef4444, #dc2626);
  border-color: #b91c1c;
  animation: pulse 1.5s infinite;
}

/* Tambola Ticket Styles */
.ticket-wrapper {
  background: var(--bg-card);
  border: 2px solid var(--border);
  border-radius: var(--radius-lg);
  padding: 14px;
  margin-bottom: 20px;
  box-shadow: var(--shadow);
  transition: border-color 0.2s, box-shadow 0.2s;
}

.ticket-wrapper.winning-ready {
  border-color: var(--gold);
  box-shadow: 0 0 16px rgba(245, 158, 11, 0.35);
}

.ticket-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 10px;
  padding-bottom: 8px;
  border-bottom: 1px dashed var(--border);
}

.ticket-id-tag {
  font-size: 0.85rem;
  font-weight: 800;
  background: var(--bg-highlight);
  color: var(--brand);
  padding: 3px 8px;
  border-radius: var(--radius-sm);
}

.ticket-grid {
  display: grid;
  grid-template-rows: repeat(3, 1fr);
  gap: 4px;
  background: var(--border);
  padding: 4px;
  border-radius: var(--radius-md);
}

.ticket-row {
  display: grid;
  grid-template-columns: repeat(9, 1fr);
  gap: 4px;
}

.ticket-cell {
  aspect-ratio: 1.1;
  min-height: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--bg-card);
  border-radius: 6px;
  font-weight: 800;
  font-size: 1.1rem;
  user-select: none;
  position: relative;
  transition: all 0.15s ease;
}

.ticket-cell.empty {
  background: var(--bg-elevated);
  opacity: 0.45;
}

.ticket-cell.number {
  color: var(--text-primary);
  cursor: pointer;
}

.ticket-cell.number:hover {
  background: var(--bg-highlight);
}

.ticket-cell.drawn-pending {
  border: 2px solid var(--warning);
  background: var(--warning-bg);
  color: var(--warning);
}

.ticket-cell.daubed {
  background: linear-gradient(135deg, #4f46e5, #6366f1);
  color: #ffffff;
  box-shadow: inset 0 2px 4px rgba(0,0,0,0.2), 0 2px 6px rgba(79, 70, 229, 0.4);
}

.ticket-cell.daubed::after {
  content: "✓";
  position: absolute;
  top: 1px;
  right: 3px;
  font-size: 0.65rem;
  font-weight: 900;
  opacity: 0.85;
}

.ticket-progress-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-top: 10px;
}

.progress-chip {
  font-size: 0.72rem;
  font-weight: 700;
  padding: 2px 8px;
  border-radius: 9999px;
  background: var(--bg-elevated);
  color: var(--text-secondary);
  border: 1px solid var(--border);
}

.progress-chip.ready {
  background: var(--gold-bg);
  color: var(--gold);
  border-color: var(--gold);
  font-weight: 800;
}

/* Claim Dock */
.claim-dock {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  padding: 16px;
  margin-bottom: 20px;
  box-shadow: var(--shadow);
}

.milestones-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 12px;
}

.milestone-card {
  border: 1px solid var(--border);
  background: var(--bg-body);
  border-radius: var(--radius-md);
  padding: 12px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 8px;
  transition: all 0.2s;
}

.milestone-card.claimed {
  background: var(--success-bg);
  border-color: var(--success);
}

.milestone-card.claim-ready {
  border-color: var(--gold);
  background: var(--gold-bg);
  box-shadow: 0 0 12px rgba(245, 158, 11, 0.4);
  animation: pulse 1.8s infinite;
}

.btn-claim {
  width: 100%;
  padding: 8px 12px;
  font-size: 0.85rem;
  font-weight: 800;
  font-family: inherit;
  border: none;
  border-radius: var(--radius-sm);
  background: var(--brand);
  color: #fff;
  cursor: pointer;
  transition: all 0.15s;
}

.btn-claim:hover:not(:disabled) {
  background: var(--brand-hover);
}

.btn-claim:disabled {
  opacity: 0.55;
  cursor: not-allowed;
  background: var(--text-muted);
}

.btn-claim.ready {
  background: linear-gradient(135deg, #d97706, #f59e0b);
  box-shadow: 0 2px 8px rgba(245, 158, 11, 0.4);
}

/* Tables */
.table-wrapper {
  overflow-x: auto;
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
}

.data-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.9rem;
  text-align: left;
}

.data-table th {
  background: var(--bg-elevated);
  padding: 10px 14px;
  font-weight: 700;
  color: var(--text-secondary);
  border-bottom: 1px solid var(--border);
}

.data-table td {
  padding: 10px 14px;
  border-bottom: 1px solid var(--border);
  color: var(--text-primary);
}

.data-table tr:last-child td {
  border-bottom: none;
}

/* Modals */
.modal-overlay {
  display: none;
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.65);
  backdrop-filter: blur(4px);
  z-index: 100;
  align-items: center;
  justify-content: center;
  padding: 16px;
}

.modal-overlay.open {
  display: flex;
}

.modal-box {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: var(--radius-xl);
  padding: 24px;
  width: 100%;
  max-width: 560px;
  max-height: 90vh;
  overflow-y: auto;
  box-shadow: var(--shadow-lg);
  animation: modalEnter 0.25s cubic-bezier(0.16, 1, 0.3, 1);
}

@keyframes modalEnter {
  from { opacity: 0; transform: scale(0.92); }
  to { opacity: 1; transform: scale(1); }
}

.modal-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 16px;
  padding-bottom: 10px;
  border-bottom: 1px solid var(--border);
}

.btn-close {
  background: transparent;
  border: none;
  font-size: 1.5rem;
  color: var(--text-muted);
  cursor: pointer;
  line-height: 1;
}

/* Confetti Canvas */
#confettiCanvas {
  position: fixed;
  inset: 0;
  pointer-events: none;
  z-index: 200;
}

/* Toast Notifications */
.toast-container {
  position: fixed;
  bottom: 20px;
  right: 20px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  z-index: 150;
  max-width: 380px;
}

.toast {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  padding: 12px 16px;
  box-shadow: var(--shadow-lg);
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 0.9rem;
  font-weight: 600;
  animation: toastIn 0.3s ease;
}

.toast.success { border-left: 4px solid var(--success); }
.toast.error { border-left: 4px solid var(--danger); }
.toast.warning { border-left: 4px solid var(--warning); }
.toast.info { border-left: 4px solid var(--brand); }

@keyframes toastIn {
  from { transform: translateX(50px); opacity: 0; }
  to { transform: translateX(0); opacity: 1; }
}

/* Mobile Adjustments */
@media (max-width: 600px) {
  .ticket-cell {
    font-size: 0.95rem;
    min-height: 36px;
  }
  .master-grid {
    grid-template-columns: repeat(9, 1fr);
  }
  .ball-wrapper {
    width: 110px;
    height: 110px;
  }
  .ball-sphere {
    width: 110px;
    height: 110px;
  }
  .ball-number {
    font-size: 3rem;
  }
}
"""

print("get_css defined successfully")

def get_html_body():
    return """
  <canvas id="confettiCanvas"></canvas>
  <div class="toast-container" id="toastContainer"></div>

  <!-- Navigation Bar -->
  <header class="navbar">
    <div class="nav-brand">
      <span>🎲</span>
      <span>TAMBOLA LIVE</span>
      <span class="brand-badge">PRO</span>
    </div>
    <div class="nav-controls">
      <div id="engineModeBadge" style="display:inline-flex;"></div>
      <div id="roomBadgeNav" style="display:none;" class="btn-icon">
        <span style="font-size:0.75rem; color:var(--text-muted);">ROOM:</span>
        <strong id="navRoomCodeText" style="color:var(--brand); font-family:monospace;">---</strong>
      </div>
      <button class="btn-icon" id="btnVoiceToggle" title="Toggle Voice Announcements">
        <span id="voiceIcon">🔊</span> <span style="display:none;" class="hide-sm" id="voiceText">Voice</span>
      </button>
      <button class="btn-icon" id="btnAudioToggle" title="Toggle Sound Effects">
        <span id="audioIcon">🎵</span>
      </button>
      <button class="btn-icon" id="btnThemeToggle" title="Toggle Dark/Light Mode">
        <span id="themeIcon">🌙</span>
      </button>
      <button class="btn-icon" id="btnRulesModal" title="Rules & How to Play">
        <span>📖</span>
      </button>
      <button class="btn-icon" id="btnChangelogModal" title="Version & Changelog">
        <span style="font-size:0.75rem; font-weight:800; background:var(--bg-card); padding:2px 6px; border-radius:4px; border:1px solid var(--border);">v1.0.0</span>
      </button>
    </div>
  </header>

  <main class="container">
    <!-- SCREEN 1: WELCOME / ROLE PICKER -->
    <section id="screen-welcome" class="screen active">
      <div class="welcome-card">
        <div class="welcome-hero-icon">🎱</div>
        <h1 style="font-size:1.8rem; font-weight:800; margin-bottom:8px;">Tambola / Housie Online</h1>
        <p style="color:var(--text-secondary); font-size:0.95rem;">Real-time multiplayer game for mobile and laptop browsers</p>

        <!-- File:// URL Notice Banner -->
        <div id="fileProtocolNotice" style="display:none; margin:16px 0; background:var(--gold-bg); border:1px solid var(--gold); border-radius:var(--radius-sm); padding:10px 14px; font-size:0.85rem; color:var(--text-primary); text-align:left;">
          <div style="font-weight:700; color:var(--gold); margin-bottom:2px;">⚡ Viewing Local File (Standalone Mode)</div>
          <div>To enable multi-device LAN play with mobile phones, make sure the server is running and open:</div>
          <div style="margin-top:6px; display:flex; gap:8px; align-items:center;">
            <a href="http://localhost:8888" style="font-weight:800; font-family:monospace; color:var(--brand); text-decoration:underline;">http://localhost:8888</a>
            <button class="btn-secondary" style="font-size:0.75rem; padding:3px 8px;" onclick="window.location.href='http://localhost:8888'">Open Server URL ➔</button>
          </div>
        </div>

        <div class="welcome-tabs">
          <button class="welcome-tab active" id="tabBtnJoin" onclick="switchWelcomeTab('join')">Join as Player</button>
          <button class="welcome-tab" id="tabBtnHost" onclick="switchWelcomeTab('host')">Host as Organiser</button>
          <button class="welcome-tab" id="tabBtnDemo" onclick="switchWelcomeTab('demo')">Solo Demo Mode</button>
        </div>

        <!-- Join Tab -->
        <div id="tabContentJoin">
          <div class="form-group">
            <label class="form-label">Game Room Code</label>
            <input type="text" id="inputJoinCode" class="form-input" placeholder="e.g. TBL-101" style="text-transform:uppercase; font-family:monospace; font-weight:700; font-size:1.1rem; letter-spacing:1px;" maxlength="12">
          </div>
          <div class="form-group">
            <label class="form-label">Your Name</label>
            <input type="text" id="inputJoinName" class="form-input" placeholder="e.g. Priya Sharma" maxlength="30">
          </div>
          <button class="btn-primary" id="btnJoinRoom" onclick="handleJoinRoom()">Join Game Room ➔</button>
        </div>

        <!-- Host Tab -->
        <div id="tabContentHost" style="display:none;">
          <div class="form-group">
            <label class="form-label">Organiser / Host Name</label>
            <input type="text" id="inputHostName" class="form-input" placeholder="e.g. Jayadeep" value="Organiser" maxlength="30">
          </div>
          <div class="form-group">
            <label class="form-label">Custom Room Code (Optional)</label>
            <input type="text" id="inputHostCustomCode" class="form-input" placeholder="Leave blank for auto-generated" style="text-transform:uppercase; font-family:monospace;" maxlength="12">
          </div>
          <div class="form-group">
            <label class="form-label">Ticket Base Price (₹ / pts)</label>
            <input type="number" id="inputHostTicketPrice" class="form-input" value="50" min="0" step="5">
          </div>
          <button class="btn-primary" id="btnCreateRoom" onclick="handleCreateRoom()">Create Room & Open Host Console ➔</button>
        </div>

        <!-- Demo Tab -->
        <div id="tabContentDemo" style="display:none;">
          <p style="color:var(--text-secondary); margin-bottom:20px; font-size:0.95rem;">
            Test the complete Tambola experience immediately on this device! Creates a live sandbox with 3 mock players (Alice, Bob, Charlie) and auto-issues tickets so you can test calling numbers, approvals, discounts, and milestone claims.
          </p>
          <button class="btn-primary" style="background:linear-gradient(135deg, #10b981, #059669);" onclick="handleStartDemo()">Launch Interactive Sandbox Demo 🚀</button>
        </div>
      </div>
    </section>

    <!-- SCREEN 2: ORGANISER CONSOLE -->
    <section id="screen-organiser" class="screen">
      <!-- Host Top Banner -->
      <div class="card" style="margin-bottom:16px;">
        <div style="display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:12px;">
          <div>
            <div style="display:flex; align-items:center; gap:10px; margin-bottom:4px;">
              <span style="font-size:0.8rem; font-weight:700; color:var(--text-muted);">GAME ROOM</span>
              <span id="orgRoomCodeDisplay" style="font-size:1.4rem; font-weight:900; color:var(--brand); font-family:monospace; letter-spacing:1px;">TBL-000</span>
              <span id="orgGameStatusBadge" class="status-chip lobby">LOBBY</span>
            </div>
            <div style="font-size:0.85rem; color:var(--text-secondary); display:flex; align-items:center; gap:8px;">
              <span>Share URL:</span>
              <code id="orgShareUrlDisplay" style="background:var(--bg-elevated); padding:2px 6px; border-radius:4px; font-weight:600;">http://localhost:8888</code>
            </div>
          </div>
          <div style="display:flex; flex-wrap:wrap; gap:8px;">
            <button class="btn-icon" onclick="openShareModal()" style="background:var(--bg-highlight); color:var(--brand); border-color:var(--brand);">
              <span>📲</span> <strong>Invite / QR Code</strong>
            </button>
            <button class="btn-icon" onclick="copyShareLink()">
              <span>📋</span> Copy Link
            </button>
            <button class="btn-icon" id="btnOrgStartGame" onclick="handleStartGame()" style="background:var(--success); color:#fff; border:none;">
              <span>▶</span> Start Game
            </button>
            <button class="btn-icon" id="btnOrgPauseGame" onclick="handlePauseGame()" style="display:none;">
              <span>⏸</span> Pause
            </button>
            <button class="btn-icon" id="btnOrgResumeGame" onclick="handleResumeGame()" style="display:none; background:var(--warning); color:#fff; border:none;">
              <span>▶</span> Resume
            </button>
            <button class="btn-icon" onclick="openResetModal()" style="color:var(--danger);">
              <span>🔄</span> Reset Game
            </button>
          </div>
        </div>

        <!-- Quick Summary Stats -->
        <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(130px, 1fr)); gap:10px; margin-top:16px; padding-top:14px; border-top:1px solid var(--border);">
          <div style="background:var(--bg-elevated); padding:10px; border-radius:var(--radius-sm); text-align:center;">
            <div style="font-size:0.75rem; font-weight:700; color:var(--text-muted); text-transform:uppercase;">Players</div>
            <div id="orgStatPlayers" style="font-size:1.3rem; font-weight:800; color:var(--text-primary);">0</div>
          </div>
          <div style="background:var(--bg-elevated); padding:10px; border-radius:var(--radius-sm); text-align:center;">
            <div style="font-size:0.75rem; font-weight:700; color:var(--text-muted); text-transform:uppercase;">Tickets Issued</div>
            <div id="orgStatTickets" style="font-size:1.3rem; font-weight:800; color:var(--brand);">0</div>
          </div>
          <div style="background:var(--bg-elevated); padding:10px; border-radius:var(--radius-sm); text-align:center;">
            <div style="font-size:0.75rem; font-weight:700; color:var(--text-muted); text-transform:uppercase;">Numbers Drawn</div>
            <div id="orgStatDrawn" style="font-size:1.3rem; font-weight:800; color:var(--success);">0 / 90</div>
          </div>
          <div style="background:var(--bg-elevated); padding:10px; border-radius:var(--radius-sm); text-align:center;">
            <div style="font-size:0.75rem; font-weight:700; color:var(--text-muted); text-transform:uppercase;">Milestones Won</div>
            <div id="orgStatMilestones" style="font-size:1.3rem; font-weight:800; color:var(--gold);">0 / 10</div>
          </div>
          <div style="background:var(--bg-elevated); padding:10px; border-radius:var(--radius-sm); text-align:center;">
            <div style="font-size:0.75rem; font-weight:700; color:var(--text-muted); text-transform:uppercase;">Ticket Sales</div>
            <div id="orgStatSalesStatus" style="font-size:0.95rem; font-weight:800; color:var(--success);">OPEN</div>
          </div>
        </div>
      </div>

      <!-- Main Host Grid -->
      <div class="org-grid">
        <!-- Left: Caller Station -->
        <div>
          <div class="card caller-station">
            <div class="ball-wrapper">
              <div class="ball-sphere" id="orgBallSphere">
                <span style="font-size:0.7rem; letter-spacing:1px; opacity:0.8; text-transform:uppercase;">BALL</span>
                <span class="ball-number" id="orgCurrentBallNumber">--</span>
              </div>
            </div>
            <div class="ball-slang" id="orgBallSlang">Ready to roll...</div>

            <div class="caller-actions">
              <button class="btn-draw" id="btnOrgDrawNext" onclick="handleDrawNumber()">
                🎲 DRAW NEXT NUMBER <span style="font-size:0.75rem; font-weight:600; opacity:0.85;">(Space)</span>
              </button>

              <div class="auto-draw-box">
                <div style="display:flex; align-items:center; gap:8px;">
                  <input type="checkbox" id="checkAutoDraw" onchange="toggleAutoDraw(this.checked)" style="transform:scale(1.2); cursor:pointer;">
                  <label for="checkAutoDraw" style="cursor:pointer;">Auto-Draw Numbers</label>
                </div>
                <select id="selectAutoDrawSpeed" onchange="changeAutoDrawSpeed(this.value)" class="form-input" style="width:auto; padding:4px 8px; font-size:0.8rem;">
                  <option value="3">3 sec</option>
                  <option value="5" selected>5 sec</option>
                  <option value="8">8 sec</option>
                  <option value="10">10 sec</option>
                </select>
              </div>

              <!-- Last 5 Numbers Strip -->
              <div style="margin-top:10px;">
                <div style="font-size:0.75rem; font-weight:700; color:var(--text-muted); text-transform:uppercase; margin-bottom:6px;">Recent 5 Numbers</div>
                <div class="recent-strip" id="orgRecentStrip">
                  <div class="recent-ball">-</div>
                  <div class="recent-ball">-</div>
                  <div class="recent-ball">-</div>
                  <div class="recent-ball">-</div>
                  <div class="recent-ball">-</div>
                </div>
              </div>
            </div>
          </div>

          <!-- Pending Ticket Approval Card -->
          <div class="card">
            <div class="card-header">
              <div class="card-title">
                <span>🎟️</span>
                <span>Ticket Requests</span>
                <span id="pendingRequestCountBadge" class="brand-badge" style="background:var(--warning);">0</span>
              </div>
              <div style="display:flex; gap:6px;">
                <button class="btn-secondary" style="font-size:0.75rem; padding:4px 8px;" onclick="handleApproveAllRequests()">Approve All</button>
                <button class="btn-secondary" style="font-size:0.75rem; padding:4px 8px;" onclick="openDirectIssueModal()">+ Direct Issue</button>
              </div>
            </div>
            <div id="pendingRequestsContainer" style="max-height:280px; overflow-y:auto;">
              <p style="color:var(--text-muted); font-size:0.85rem; text-align:center; padding:16px 0;">No pending ticket requests</p>
            </div>
          </div>
        </div>

        <!-- Right: Master Board & Management Tabs -->
        <div>
          <!-- Tab Buttons for Right Column -->
          <div class="welcome-tabs" style="margin-top:0; margin-bottom:16px;">
            <button class="welcome-tab active" id="tabOrgBtnBoard" onclick="switchOrgRightTab('board')">Master 90-Board</button>
            <button class="welcome-tab" id="tabOrgBtnMilestones" onclick="switchOrgRightTab('milestones')">Milestones & Prizes</button>
            <button class="welcome-tab" id="tabOrgBtnPlayers" onclick="switchOrgRightTab('players')">Players & Tickets</button>
            <button class="welcome-tab" id="tabOrgBtnAudit" onclick="switchOrgRightTab('audit')">Claims Log & Vouchers</button>
          </div>

          <!-- TAB 1: Master 90 Grid -->
          <div id="tabOrgContentBoard" class="card">
            <div class="card-header">
              <div class="card-title">
                <span>📋</span> Master Caller Board (1-90)
              </div>
              <div style="font-size:0.85rem; color:var(--text-muted);">
                Green = Called &nbsp;|&nbsp; Red = Latest Ball
              </div>
            </div>
            <div class="master-grid" id="orgMasterGrid"></div>
          </div>

          <!-- TAB 2: Milestones & Prizes -->
          <div id="tabOrgContentMilestones" class="card" style="display:none;">
            <div class="card-header">
              <div class="card-title">
                <span>🏆</span> Winning Milestones & Prize Structure
              </div>
              <div style="display:flex; gap:8px;">
                <button class="btn-secondary" style="font-size:0.8rem; padding:6px 12px;" onclick="openMilestoneSettingsModal()">⚙️ Bulk Edit Milestones</button>
              </div>
            </div>
            <p style="font-size:0.85rem; color:var(--text-secondary); margin-bottom:14px;">
              Customize prize amounts, enable 2nd to 5th Full Houses, and adjust next-ticket discount vouchers (10% to 100%) awarded to Full House winners.
            </p>
            <div class="milestones-grid" id="orgMilestonesGrid"></div>
          </div>

          <!-- TAB 3: Players & Tickets -->
          <div id="tabOrgContentPlayers" class="card" style="display:none;">
            <div class="card-header">
              <div class="card-title">
                <span>👥</span> Joined Players & Issued Tickets
              </div>
              <button class="btn-secondary" style="font-size:0.8rem; padding:6px 12px;" onclick="openDirectIssueModal()">+ Issue Tickets to Player</button>
            </div>
            <div class="table-wrapper">
              <table class="data-table">
                <thead>
                  <tr>
                    <th>Player</th>
                    <th>Role</th>
                    <th>Tickets</th>
                    <th>Actions</th>
                  </tr>
                </thead>
                <tbody id="orgPlayersTableBody">
                  <tr><td colspan="4" style="text-align:center; color:var(--text-muted);">No players joined yet</td></tr>
                </tbody>
              </table>
            </div>
          </div>

          <!-- TAB 4: Claims Log & Vouchers -->
          <div id="tabOrgContentAudit" class="card" style="display:none;">
            <div class="card-header">
              <div class="card-title">
                <span>🔍</span> Live Claims Audit & Bogey Log
              </div>
            </div>
            <div class="table-wrapper" style="margin-bottom:20px;">
              <table class="data-table">
                <thead>
                  <tr>
                    <th>Time</th>
                    <th>Player</th>
                    <th>Ticket #</th>
                    <th>Milestone</th>
                    <th>Status</th>
                    <th>Details</th>
                  </tr>
                </thead>
                <tbody id="orgClaimsLogTableBody">
                  <tr><td colspan="6" style="text-align:center; color:var(--text-muted);">No claims submitted yet</td></tr>
                </tbody>
              </table>
            </div>

            <div class="card-header">
              <div class="card-title">
                <span>🎟️</span> Generated Discount Vouchers Ledger (2nd - 5th FH)
              </div>
            </div>
            <div class="table-wrapper">
              <table class="data-table">
                <thead>
                  <tr>
                    <th>Voucher Code</th>
                    <th>Awarded To</th>
                    <th>From Milestone</th>
                    <th>Discount</th>
                    <th>Status</th>
                  </tr>
                </thead>
                <tbody id="orgVouchersTableBody">
                  <tr><td colspan="5" style="text-align:center; color:var(--text-muted);">No discount vouchers generated yet</td></tr>
                </tbody>
              </table>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SCREEN 3: PLAYER CONSOLE -->
    <section id="screen-player" class="screen">
      <!-- Player Header Card -->
      <div class="card" style="margin-bottom:16px;">
        <div style="display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:10px;">
          <div>
            <div style="display:flex; align-items:center; gap:8px;">
              <span style="font-size:0.8rem; font-weight:700; color:var(--text-muted);">PLAYER:</span>
              <strong id="playerDisplayName" style="font-size:1.1rem; color:var(--text-primary);">Player</strong>
              <span id="playerGameStatusBadge" class="status-chip lobby">LOBBY</span>
            </div>
            <div style="font-size:0.85rem; color:var(--text-secondary); margin-top:2px;">
              Room: <strong id="playerRoomCodeDisplay" style="color:var(--brand); font-family:monospace;">TBL-000</strong> &nbsp;|&nbsp;
              Tickets: <strong id="playerTicketCountBadge" style="color:var(--brand);">0</strong>
            </div>
          </div>

          <div style="display:flex; flex-wrap:wrap; gap:8px;">
            <button class="btn-icon" onclick="openPlayerVouchersModal()" style="background:var(--gold-bg); color:var(--gold); border-color:var(--gold);">
              <span>🎟️</span> <strong>My Vouchers (<span id="playerVoucherCount">0</span>)</strong>
            </button>
            <button class="btn-icon" onclick="openMasterBoardModal()">
              <span>📋</span> View 90-Board
            </button>
            <div style="display:inline-flex; align-items:center; gap:6px; background:var(--bg-elevated); padding:6px 12px; border-radius:var(--radius-sm); font-size:0.85rem; font-weight:700;">
              <input type="checkbox" id="checkPlayerAutoDaub" onchange="togglePlayerAutoDaub(this.checked)" style="cursor:pointer;">
              <label for="checkPlayerAutoDaub" style="cursor:pointer;">Auto-Daub</label>
            </div>
          </div>
        </div>
      </div>

      <!-- Ticket Purchase Form (Visible only during LOBBY) -->
      <div id="playerTicketBuySection" class="card">
        <div class="card-header">
          <div class="card-title">
            <span>🛒</span> Buy Tambola Tickets
          </div>
          <span style="font-size:0.85rem; color:var(--text-muted);">Price per ticket: <strong id="playerTicketUnitPrice" style="color:var(--text-primary);">₹50</strong></span>
        </div>
        <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(260px, 1fr)); gap:16px; align-items:center;">
          <div>
            <label class="form-label">Select Number of Tickets (1 - 6)</label>
            <div style="display:flex; gap:8px; margin-top:6px;" id="ticketCountSelectorButtons">
              <button type="button" class="btn-secondary" style="flex:1; font-weight:800;" onclick="selectBuyTicketCount(1)">1</button>
              <button type="button" class="btn-secondary" style="flex:1; font-weight:800;" onclick="selectBuyTicketCount(2)">2</button>
              <button type="button" class="btn-secondary" style="flex:1; font-weight:800;" onclick="selectBuyTicketCount(3)">3</button>
              <button type="button" class="btn-secondary" style="flex:1; font-weight:800;" onclick="selectBuyTicketCount(4)">4</button>
              <button type="button" class="btn-secondary" style="flex:1; font-weight:800;" onclick="selectBuyTicketCount(5)">5</button>
              <button type="button" class="btn-secondary" style="flex:1; font-weight:800;" onclick="selectBuyTicketCount(6)">6</button>
            </div>
            <input type="hidden" id="inputSelectedTicketCount" value="1">
          </div>

          <div>
            <label class="form-label">Discount Voucher Code (Optional)</label>
            <div style="display:flex; gap:8px;">
              <input type="text" id="inputBuyVoucherCode" class="form-input" placeholder="e.g. DISC-FULLHOUSE2-XXXX" style="text-transform:uppercase; font-family:monospace; font-size:0.85rem;">
              <button type="button" class="btn-secondary" onclick="applyVoucherPreview()">Apply</button>
            </div>
            <div id="voucherDiscountNotice" style="font-size:0.8rem; font-weight:700; color:var(--success); margin-top:4px; display:none;"></div>
          </div>
        </div>

        <div style="display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:12px; margin-top:16px; padding-top:14px; border-top:1px solid var(--border);">
          <div>
            <span style="font-size:0.9rem; color:var(--text-secondary);">Total to pay:</span>
            <strong id="buyFinalPriceDisplay" style="font-size:1.3rem; color:var(--brand); margin-left:6px;">₹50</strong>
            <span id="buyOriginalPriceStrikethrough" style="font-size:0.9rem; text-decoration:line-through; color:var(--text-muted); margin-left:6px; display:none;">₹100</span>
          </div>
          <button class="btn-primary" style="width:auto; padding:10px 24px;" onclick="handleRequestTickets()">
            Confirm & Request Tickets ➔
          </button>
        </div>

        <!-- Pending Purchase Status Banner -->
        <div id="playerPendingBuyBanner" style="display:none; margin-top:14px; background:var(--warning-bg); border:1px solid var(--warning); border-radius:var(--radius-sm); padding:10px 14px; font-size:0.85rem; color:var(--warning); font-weight:700;">
          ⏳ Your ticket request is pending approval by the organiser. Tickets will appear below automatically once confirmed!
        </div>
      </div>

      <!-- Ticket Sales Closed Banner (Visible once game starts) -->
      <div id="playerSalesLockedBanner" style="display:none; margin-bottom:16px; background:var(--bg-elevated); border:1px solid var(--border); border-radius:var(--radius-md); padding:12px 16px; font-size:0.9rem; color:var(--text-secondary); text-align:center;">
        🔒 <strong>Ticket sales are now closed!</strong> The game is in progress. Good luck!
      </div>

      <!-- Live Calling Strip on Player Screen -->
      <div class="card" style="padding:14px 20px; margin-bottom:16px;">
        <div style="display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:14px;">
          <div style="display:flex; align-items:center; gap:14px;">
            <div style="width:58px; height:58px; border-radius:50%; background:radial-gradient(circle at 35% 30%, #ff5252, #d32f2f, #8b0000); box-shadow:0 4px 12px rgba(211,47,47,0.4); display:flex; align-items:center; justify-content:center; color:#fff; font-size:2rem; font-weight:900; font-family:'Impact',sans-serif;" id="playerCurrentBallSphere">
              --
            </div>
            <div>
              <div style="font-size:0.75rem; font-weight:700; color:var(--text-muted); text-transform:uppercase;">CURRENT NUMBER CALLED</div>
              <div id="playerCurrentBallSlang" style="font-size:1rem; font-weight:800; color:var(--gold); font-style:italic;">Awaiting first draw...</div>
            </div>
          </div>

          <div>
            <div style="font-size:0.75rem; font-weight:700; color:var(--text-muted); text-transform:uppercase; margin-bottom:4px;">LAST 5 CALLED NUMBERS</div>
            <div class="recent-strip" id="playerRecentStrip">
              <div class="recent-ball">-</div>
              <div class="recent-ball">-</div>
              <div class="recent-ball">-</div>
              <div class="recent-ball">-</div>
              <div class="recent-ball">-</div>
            </div>
          </div>
        </div>
      </div>

      <!-- Milestones Claim Dock for Player -->
      <div class="claim-dock">
        <div class="card-header" style="margin-bottom:12px;">
          <div class="card-title">
            <span>🏆</span> Claim Winning Milestones
          </div>
          <span style="font-size:0.8rem; color:var(--text-muted);">Qualifying buttons turn gold and pulse!</span>
        </div>
        <div class="milestones-grid" id="playerMilestonesGrid"></div>
      </div>

      <!-- Player's Tickets Container -->
      <div>
        <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:12px;">
          <h2 style="font-size:1.2rem; font-weight:800; color:var(--text-primary); display:flex; align-items:center; gap:8px;">
            <span>🎟️</span> My Tambola Tickets (<span id="playerTicketsCountHeader">0</span>)
          </h2>
          <span style="font-size:0.8rem; color:var(--text-muted);">Tap any number to daub/un-daub</span>
        </div>
        <div id="playerTicketsContainer">
          <div class="card" style="text-align:center; padding:32px 16px;">
            <p style="color:var(--text-muted); font-size:1rem; margin-bottom:10px;">You do not have any tickets yet.</p>
            <p style="color:var(--text-secondary); font-size:0.9rem;">Choose ticket count above and submit your purchase request!</p>
          </div>
        </div>
      </div>
    </section>
  </main>

  <!-- MODAL: Share / QR Code Modal -->
  <div class="modal-overlay" id="modalShare">
    <div class="modal-box" style="text-align:center;">
      <div class="modal-header">
        <div class="card-title"><span>📲</span> Share Game with Players</div>
        <button class="btn-close" onclick="closeModal('modalShare')">&times;</button>
      </div>
      <p style="color:var(--text-secondary); font-size:0.9rem; margin-bottom:16px;">
        Players on the same Wi-Fi/LAN can scan this QR code on iPhone/Android to join instantly!
      </p>
      
      <!-- Pure SVG QR Code Container -->
      <div id="qrCodeContainer" style="background:#ffffff; padding:16px; border-radius:var(--radius-md); display:inline-block; margin-bottom:16px; box-shadow:var(--shadow);"></div>

      <div style="margin-bottom:16px;">
        <div style="font-size:0.75rem; font-weight:700; color:var(--text-muted); text-transform:uppercase;">GAME ROOM CODE</div>
        <div id="modalShareRoomCode" style="font-size:2.2rem; font-weight:900; color:var(--brand); font-family:monospace; letter-spacing:2px;">TBL-000</div>
      </div>

      <div style="margin-bottom:18px;">
        <div style="font-size:0.75rem; font-weight:700; color:var(--text-muted); text-transform:uppercase;">INVITE LINK</div>
        <input type="text" id="modalShareUrlInput" class="form-input" readonly style="font-size:0.85rem; text-align:center; margin-top:4px;">
      </div>

      <div style="display:flex; gap:10px;">
        <button class="btn-primary" onclick="copyShareLink()" style="flex:1;">📋 Copy Link</button>
        <button class="btn-secondary" onclick="shareOnWhatsApp()" style="flex:1;">💬 WhatsApp</button>
      </div>
    </div>
  </div>

  <!-- MODAL: Full Master 90-Board -->
  <div class="modal-overlay" id="modalMasterBoard">
    <div class="modal-box" style="max-width:680px;">
      <div class="modal-header">
        <div class="card-title"><span>📋</span> Complete Master 90-Number Board</div>
        <button class="btn-close" onclick="closeModal('modalMasterBoard')">&times;</button>
      </div>
      <div class="master-grid" id="modalMasterGrid" style="margin-bottom:16px;"></div>
      <button class="btn-secondary" style="width:100%;" onclick="closeModal('modalMasterBoard')">Close Board</button>
    </div>
  </div>

  <!-- MODAL: View Player Tickets (Organiser tool) -->
  <div class="modal-overlay" id="modalPlayerTickets">
    <div class="modal-box" style="max-width:760px;">
      <div class="modal-header">
        <div class="card-title"><span id="modalPlayerTicketsTitle">Player's Tickets</span></div>
        <button class="btn-close" onclick="closeModal('modalPlayerTickets')">&times;</button>
      </div>
      <div id="modalPlayerTicketsContent"></div>
    </div>
  </div>

  <!-- MODAL: Milestone & Prize Configuration -->
  <div class="modal-overlay" id="modalMilestoneSettings">
    <div class="modal-box" style="max-width:640px;">
      <div class="modal-header">
        <div class="card-title"><span>⚙️</span> Milestone & Prize Settings</div>
        <button class="btn-close" onclick="closeModal('modalMilestoneSettings')">&times;</button>
      </div>
      <p style="font-size:0.85rem; color:var(--text-secondary); margin-bottom:14px;">
        Toggle milestones ON/OFF, set cash/points prize values, and customize next-ticket discount vouchers (10% to 100%) for 2nd through 5th Full House.
      </p>
      <div id="milestoneSettingsList" style="display:flex; flex-direction:column; gap:12px; margin-bottom:20px;"></div>
      <div style="display:flex; gap:10px;">
        <button class="btn-primary" onclick="saveMilestoneSettings()">Save Changes ➔</button>
        <button class="btn-secondary" onclick="closeModal('modalMilestoneSettings')">Cancel</button>
      </div>
    </div>
  </div>

  <!-- MODAL: Player's Vouchers Wallet -->
  <div class="modal-overlay" id="modalPlayerVouchers">
    <div class="modal-box" style="max-width:520px;">
      <div class="modal-header">
        <div class="card-title"><span>🎟️</span> My Discount Vouchers Wallet</div>
        <button class="btn-close" onclick="closeModal('modalPlayerVouchers')">&times;</button>
      </div>
      <p style="font-size:0.85rem; color:var(--text-secondary); margin-bottom:14px;">
        These discount codes were won from Full House stages. Use them on your next ticket purchase!
      </p>
      <div id="playerVouchersList" style="display:flex; flex-direction:column; gap:10px; margin-bottom:16px;"></div>
      <button class="btn-secondary" style="width:100%;" onclick="closeModal('modalPlayerVouchers')">Close Wallet</button>
    </div>
  </div>

  <!-- MODAL: Direct Issue Tickets (Organiser tool) -->
  <div class="modal-overlay" id="modalDirectIssue">
    <div class="modal-box" style="max-width:440px;">
      <div class="modal-header">
        <div class="card-title"><span>🎟️</span> Direct Issue Tickets</div>
        <button class="btn-close" onclick="closeModal('modalDirectIssue')">&times;</button>
      </div>
      <div class="form-group">
        <label class="form-label">Player Name</label>
        <input type="text" id="inputDirectPlayerName" class="form-input" placeholder="e.g. Rahul Verma">
      </div>
      <div class="form-group">
        <label class="form-label">Number of Tickets</label>
        <select id="selectDirectTicketCount" class="form-input">
          <option value="1">1 Ticket</option>
          <option value="2">2 Tickets</option>
          <option value="3">3 Tickets</option>
          <option value="4">4 Tickets</option>
          <option value="5">5 Tickets</option>
          <option value="6">6 Tickets</option>
        </select>
      </div>
      <div style="display:flex; gap:10px;">
        <button class="btn-primary" onclick="handleDirectIssueTickets()">Issue Tickets Now</button>
        <button class="btn-secondary" onclick="closeModal('modalDirectIssue')">Cancel</button>
      </div>
    </div>
  </div>

  <!-- MODAL: Win Celebration -->
  <div class="modal-overlay" id="modalCelebration">
    <div class="modal-box" style="text-align:center;">
      <div style="font-size:3.5rem; margin-bottom:10px;">🎉 🏆 👑</div>
      <h2 style="font-size:1.6rem; font-weight:900; color:var(--gold); margin-bottom:6px;">CONGRATULATIONS!</h2>
      <div id="celebrationMilestoneName" style="font-size:1.2rem; font-weight:800; color:var(--brand); margin-bottom:8px;">1st Full House</div>
      <p id="celebrationWinnerDesc" style="color:var(--text-secondary); font-size:0.95rem; margin-bottom:16px;">
        Ticket has successfully claimed this prize!
      </p>
      
      <div style="background:var(--bg-elevated); padding:14px; border-radius:var(--radius-md); margin-bottom:16px;">
        <div style="font-size:0.8rem; font-weight:700; color:var(--text-muted); text-transform:uppercase;">PRIZE WON</div>
        <div id="celebrationPrizeAmount" style="font-size:1.8rem; font-weight:900; color:var(--success);">₹500</div>
      </div>

      <!-- Voucher Section if FH2..5 -->
      <div id="celebrationVoucherBox" style="display:none; background:var(--gold-bg); border:1px dashed var(--gold); border-radius:var(--radius-md); padding:14px; margin-bottom:16px;">
        <div style="font-size:0.75rem; font-weight:800; color:var(--gold); text-transform:uppercase;">EXCLUSIVE BONUS VOUCHER!</div>
        <div style="font-size:0.9rem; color:var(--text-primary); margin:4px 0;">You earned a <strong id="celebrationVoucherDiscountPct">25%</strong> discount on your next ticket purchase!</div>
        <code id="celebrationVoucherCode" style="display:inline-block; font-size:1.1rem; font-weight:900; background:var(--bg-card); padding:4px 10px; border-radius:4px; border:1px solid var(--border); margin:6px 0; font-family:monospace;">DISC-FH2-XXXX</code>
        <br>
        <button class="btn-secondary" style="font-size:0.8rem; padding:4px 10px; margin-top:4px;" onclick="copyCelebrationVoucher()">📋 Copy Voucher Code</button>
      </div>

      <button class="btn-primary" onclick="closeModal('modalCelebration')">Hooray! Continue Game ➔</button>
    </div>
  </div>

  <!-- MODAL: Rules & Info -->
  <div class="modal-overlay" id="modalRules">
    <div class="modal-box" style="max-width:600px;">
      <div class="modal-header">
        <div class="card-title"><span>📖</span> Tambola / Housie Rules & Milestones</div>
        <button class="btn-close" onclick="closeModal('modalRules')">&times;</button>
      </div>
      <div style="font-size:0.9rem; color:var(--text-secondary); line-height:1.6; display:flex; flex-direction:column; gap:12px;">
        <p><strong>Tambola (also known as Housie)</strong> is played with 90 numbers (1 to 90) and authentic 3x9 tickets containing 15 numbers (5 per row).</p>
        <div>
          <h4 style="color:var(--text-primary); margin-bottom:4px;">Standard Winning Milestones:</h4>
          <ul style="padding-left:20px;">
            <li><strong>Fast 5 / Early 5:</strong> First ticket to have any 5 called numbers marked.</li>
            <li><strong>Four Corners:</strong> The 1st and last numbers of the top and bottom rows (4 numbers total).</li>
            <li><strong>First Row (Top Line):</strong> All 5 numbers in row 1 marked.</li>
            <li><strong>Second Row (Middle Line):</strong> All 5 numbers in row 2 marked.</li>
            <li><strong>Third Row (Bottom Line):</strong> All 5 numbers in row 3 marked.</li>
            <li><strong>1st Full House:</strong> All 15 numbers on the ticket marked.</li>
            <li><strong>2nd to 5th Full House:</strong> The 2nd, 3rd, 4th, and 5th completed tickets. In this app, Full House 2 to 5 winners also receive configurable discount vouchers (10% to 100% OFF) for their next ticket purchases!</li>
          </ul>
        </div>
        <div style="background:var(--bg-elevated); padding:10px 14px; border-radius:var(--radius-sm);">
          <strong>⚠️ Anti-Bogey Protection:</strong> If a player claims a prize when their ticket has not actually completed all required numbers, the server flags it as a BOGEY and audits the attempt!
        </div>
      </div>
      <button class="btn-secondary" style="width:100%; margin-top:16px;" onclick="closeModal('modalRules')">Got It</button>
    </div>
  </div>

  <!-- MODAL: Changelog -->
  <div class="modal-overlay" id="modalChangelog">
    <div class="modal-box" style="max-width:540px;">
      <div class="modal-header">
        <div class="card-title"><span>🚀</span> Tambola Live Pro - Version History</div>
        <button class="btn-close" onclick="closeModal('modalChangelog')">&times;</button>
      </div>
      <div style="font-size:0.88rem; color:var(--text-secondary); line-height:1.6;">
        <div style="margin-bottom:14px; padding-bottom:10px; border-bottom:1px solid var(--border);">
          <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:4px;">
            <strong style="color:var(--text-primary); font-size:1rem;">Version 1.0.0 (Initial Release)</strong>
            <span style="font-size:0.75rem; color:var(--text-muted);">2026-10-05</span>
          </div>
          <ul style="padding-left:18px; margin-top:6px;">
            <li>Zero-dependency backend HTTP server with multi-client state synchronization.</li>
            <li>Universal browser support for iPhone, Android, Mac Safari, iPad, and desktop browsers.</li>
            <li>Organiser Console: Manual number draw, auto-draw with speed control, master 90-board, ticket request approval, and direct ticket issuance.</li>
            <li>Milestone system: Fast 5, Four Corners, Rows 1-3, and Full House 1 through 5.</li>
            <li>Full House 2 to 5 configurable next-ticket discount vouchers (10% to 100% adjustable).</li>
            <li>Strict ticket sale lock the moment game begins.</li>
            <li>Bogey claim detection with automated audit log.</li>
            <li>Integrated Web Audio API sound synthesizer and Web Speech API voice caller with classic Housie nicknames.</li>
            <li>100% self-contained pure JavaScript QR code generator for LAN mobile joining without internet dependency.</li>
            <li>Light and Dark mode support with full Safari iOS / macOS optimization.</li>
          </ul>
        </div>
      </div>
      <button class="btn-secondary" style="width:100%;" onclick="closeModal('modalChangelog')">Close</button>
    </div>
  </div>
"""

print("get_html_body defined successfully")
