# 🎲 Tambola Live Pro - Housie Multiplayer Online

A real-time, responsive online Tambola (Housie) multiplayer web application designed for mobile and laptop browsers. Powered by a standard zero-dependency Python 3 backend and a modern vanilla web frontend.

---

## 📋 Features

1. **Multiplayer Online Game**:
   - Organiser manages the game; multiple players join from mobile phones, tablets, or laptops.
   - Join with a unique Room Code (e.g. `TBL-849`) or by scanning the inline QR code.
2. **Ticket Purchasing & Organiser Approval**:
   - Players can choose and request 1 to 6 tickets.
   - Organiser approves/rejects ticket requests in the approval queue or uses "+ Direct Issue" to grant tickets instantly.
   - **Ticket Sales Lock**: The instant the game starts, ticket purchasing is locked and players cannot buy new tickets.
3. **Number Calling & 90-Master Board**:
   - 3D animated caller ball with 1-90 Housie slang nicknames.
   - Manual Draw button (`Spacebar` shortcut) or Auto-Draw (3s, 5s, 8s, 10s intervals).
   - Complete 90-number grid with draw sequence badges.
   - Built-in Web Speech API voice caller and Web Audio synthesizer sound effects.
4. **Winning Milestones & Prize Configuration**:
   - **Standard Milestones**: Fast 5 / Early 5, Four Corners, First Row (Top Line), Second Row (Middle Line), Third Row (Bottom Line), 1st Full House.
   - **Extended Milestones**: 2nd Full House, 3rd Full House, 4th Full House, 5th Full House.
   - Organiser can toggle milestones ON/OFF and edit cash/point prize amounts.
   - **Next-Ticket Discount Vouchers**: Winners of 2nd, 3rd, 4th, and 5th Full House receive bonus discount voucher codes (10% to 100% OFF, adjustable by host) to redeem on their next ticket purchase!
5. **Authentic Tambola Tickets & Player Interface**:
   - Strictly complies with 90-ball Tambola rules: 3 rows x 9 columns, 5 numbers per row (15 total), correct column number ranges, sorted ascending.
   - Tap-to-daub with realistic stamp animations and click sounds.
   - "Auto-Daub" toggle switch for hands-free casual play.
   - Live milestone progress chips on each ticket.
   - Claim Dock with gold glowing and pulsing buttons when a ticket qualifies.
   - Anti-Bogey protection with server-side validation and bogey audit logs.
   - Victory celebration modal with full-screen confetti explosion.
6. **Zero External Dependencies**:
   - Pure Python 3 standard library (`http.server`, `socketserver`, `json`, `threading`).
   - Pure JavaScript, HTML5, and CSS with embedded SVG QR Code generator (works 100% offline).
   - Light and Dark theme toggle with Safari iOS / macOS optimization.

---

## 🚀 Quick Start Guide

### 1. Launch the Server
In macOS Terminal, execute:
```bash
cd ~/Desktop/Dashboards/TBL
./start.sh
```
Or run directly with Python:
```bash
python3 server.py
```
This starts the game server on port `8888` and displays:
- **Local Access (Host Mac)**: `http://localhost:8888`
- **Mobile / LAN Share URL**: `http://192.168.x.x:8888`

### 2. Host a Game (Organiser)
1. Open `http://localhost:8888` in Safari.
2. Select **"Host as Organiser"**, enter your name, and click **"Create Room & Open Host Console"**.
3. Click **"Invite / QR Code"** to display the QR code and invite link on your screen.
4. Share the link or have players scan the QR code with their mobile cameras.

### 3. Join a Game (Players)
1. On iPhone, Android, or laptop, open the share URL or enter the Room Code.
2. Enter player name and click **"Join Game Room"**.
3. Select desired ticket count (1 to 6) and click **"Confirm & Request Tickets"**.
   - If holding a discount voucher from a previous Full House win, enter it in the voucher box for 10% to 100% off!

### 4. Play the Game
1. In the Organiser console, review and click **"Approve All"** on the ticket requests.
2. Click **"Start Game"** to lock ticket sales and begin calling numbers.
3. Click **"Draw Next Number"** (or press `Spacebar`), or enable **"Auto-Draw"**.
4. Numbers are called out via voice and displayed on the caller ball.
5. Players daub their tickets manually or turn on **"Auto-Daub"**.
6. When a ticket completes a milestone, the corresponding Claim button pulses in gold. The player taps **"Claim Prize Now"** to verify and claim the reward!

---

## 🛠️ Project File Structure

```
~/Desktop/Dashboards/TBL/
├── index.html            # Complete self-contained client application
├── server.py             # Multiplayer Python HTTP & state server
├── start.sh              # One-click startup script (auto-frees port & launches Safari)
├── build.py              # Build compiler to regenerate index.html from source modules
├── make_app.py           # CSS design system and HTML layouts
├── app_js.py             # JavaScript game engine, audio synthesizer, and controllers
├── CHANGELOG.md          # Version history and changelog (v1.0.0)
├── README.md             # Documentation and user guide
└── versions/
    └── v1.0.0/           # Semantic version snapshot archive
        ├── index.html
        ├── server.py
        ├── build.py
        ├── make_app.py
        ├── app_js.py
        ├── start.sh
        ├── CHANGELOG.md
        └── README.md
```

---

## 🛡️ Bug-Free Engineering & Best Practices

1. **Ticket Sales Lockout**: `room["status"] != "LOBBY"` is enforced both on the server endpoint and on the client DOM so late ticket purchases are strictly prevented.
2. **Server-Side Bogey Verification**: Milestone claims are never trusted blindly from the client. The server re-evaluates the player's ticket against the exact set of drawn numbers.
3. **Sequential Full House Integrity**: 2nd to 5th Full Houses can only be awarded in strict sequential order (1st -> 2nd -> 3rd -> 4th -> 5th), and the same ticket cannot win multiple Full House tiers.
4. **Voucher Validation**: Discount voucher codes are tied to individual player IDs, verified against unredeemed status, and marked `redeemed: true` atomically upon approval.
5. **Safari Audio Autoplay Compliance**: The `AudioContext` and Web Speech engine are resumed on the first user interaction (touch/click) to prevent iOS/macOS Safari autoplay blocking.
6. **Thread-Safe State Store**: The server uses a re-entrant lock (`threading.RLock`) across all room mutations, with atomic persistence to `tambola_state.json`.
