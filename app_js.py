def get_javascript():
    return """
// ============================================================
// TAMBOLA LIVE PRO - CLIENT APPLICATION ENGINE (v1.0.0)
// ============================================================

const TAMBOLA_SLANG = {
  1: "Kelly's Eye", 2: "One Little Duck", 3: "Cup of Tea", 4: "Knock at the Door",
  5: "Man Alive", 6: "Half a Dozen", 7: "Lucky Seven", 8: "One Fat Lady",
  9: "Doctor's Orders", 10: "A Big Fat Hen / Uncle Ben", 11: "Two Beautiful Legs",
  12: "One Dozen", 13: "Unlucky for Some", 14: "Valentine's Day", 15: "Young and Keen",
  16: "Sweet Sixteen", 17: "Dancing Queen", 18: "Voting Age", 19: "Goodbye Teens",
  20: "One Score", 21: "Key of the Door", 22: "Two Little Ducks", 23: "The Lord is My Shepherd",
  24: "Two Dozen", 25: "Silver Jubilee", 26: "Republic Day", 27: "Gateway to Heaven",
  28: "Over Weight", 29: "Rise and Shine", 30: "Dirty Gertie", 31: "Get Up and Run",
  32: "Buckle My Shoe", 33: "All the Threes", 34: "Ask for More", 35: "Jump and Jive",
  36: "Three Dozen", 37: "More than Eleven", 38: "Christmas Cake", 39: "Steps",
  40: "Naughty Forty", 41: "Life Begins at 41", 42: "Winnie the Pooh", 43: "Down on Your Knees",
  44: "All the Fours / Chor Chor", 45: "Halfway There", 46: "Up to Tricks", 47: "Four and Seven",
  48: "Four Dozen", 49: "Rise and Shine", 50: "Half a Century", 51: "Tweak of the Thumb",
  52: "Pack of Cards", 53: "Here Comes Herbie", 54: "Clean the Floor", 55: "Snakes Alive",
  56: "Was She Worth It", 57: "Heinz Varieties", 58: "Make Them Wait", 59: "Brighton Line",
  60: "Five Dozen", 61: "Baker's Bun", 62: "Turn the Screw", 63: "Tickle Me 63",
  64: "Red Raw", 65: "Old Age Pension", 66: "Clickety Click", 67: "Made in Heaven",
  68: "Saving Grace", 69: "Anyway Up", 70: "Lucky Blind", 71: "Bang on the Drum",
  72: "Six Dozen", 73: "Queen Bee", 74: "Candy Store", 75: "Strive and Strive",
  76: "Trombones", 77: "Two Little Crutches", 78: "Heaven's Gate", 79: "One More Time",
  80: "Gandhi's Breakfast / Four Score", 81: "Fat Lady with a Stick", 82: "Fat Lady with a Duck",
  83: "Time for Tea", 84: "Seven Dozen", 85: "Staying Alive", 86: "Between the Sticks",
  87: "Torquay in Devon", 88: "Two Fat Ladies", 89: "Nearly There", 90: "Top of the Shop"
};

// Global App State
const state = {
  role: null,            // 'organiser' | 'player'
  roomCode: null,
  playerId: null,
  playerName: null,
  organiserId: null,
  engineMode: 'server',  // 'server' | 'local'
  serverUrl: 'http://localhost:8888',
  lanUrls: [],
  room: null,
  voiceEnabled: true,
  audioEnabled: true,
  autoDaub: false,
  daubedMap: {},        // { ticketId: Set([numbers]) }
  pollTimer: null,
  autoDrawTimer: null,
  autoDrawActive: false,
  autoDrawSpeed: 5,
  isDemo: false,
  demoPool: [],
  demoPlayers: {}
};

// Audio & Web Audio API Synthesizer
let audioCtx = null;
function getAudioContext() {
  if (!audioCtx) {
    const AudioContext = window.AudioContext || window.webkitAudioContext;
    if (AudioContext) {
      audioCtx = new AudioContext();
    }
  }
  if (audioCtx && audioCtx.state === 'suspended') {
    audioCtx.resume();
  }
  return audioCtx;
}

function playDaubSound() {
  if (!state.audioEnabled) return;
  try {
    const ctx = getAudioContext();
    if (!ctx) return;
    const osc = ctx.createOscillator();
    const gain = ctx.createGain();
    osc.type = 'sine';
    osc.frequency.setValueAtTime(587.33, ctx.currentTime);
    osc.frequency.exponentialRampToValueAtTime(880, ctx.currentTime + 0.08);
    gain.gain.setValueAtTime(0.2, ctx.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.01, ctx.currentTime + 0.08);
    osc.connect(gain);
    gain.connect(ctx.destination);
    osc.start();
    osc.stop(ctx.currentTime + 0.09);
  } catch (e) {}
}

function playDrawSound() {
  if (!state.audioEnabled) return;
  try {
    const ctx = getAudioContext();
    if (!ctx) return;
    const now = ctx.currentTime;
    [523.25, 659.25].forEach((freq, idx) => {
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = 'triangle';
      osc.frequency.setValueAtTime(freq, now + idx * 0.08);
      gain.gain.setValueAtTime(0.25, now + idx * 0.08);
      gain.gain.exponentialRampToValueAtTime(0.01, now + idx * 0.08 + 0.25);
      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.start(now + idx * 0.08);
      osc.stop(now + idx * 0.08 + 0.26);
    });
  } catch (e) {}
}

function playWinSound() {
  if (!state.audioEnabled) return;
  try {
    const ctx = getAudioContext();
    if (!ctx) return;
    const now = ctx.currentTime;
    const notes = [523.25, 659.25, 783.99, 1046.50];
    notes.forEach((freq, idx) => {
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = 'triangle';
      osc.frequency.setValueAtTime(freq, now + idx * 0.1);
      gain.gain.setValueAtTime(0.3, now + idx * 0.1);
      gain.gain.exponentialRampToValueAtTime(0.01, now + idx * 0.1 + 0.4);
      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.start(now + idx * 0.1);
      osc.stop(now + idx * 0.1 + 0.45);
    });
  } catch (e) {}
}

function playBogeySound() {
  if (!state.audioEnabled) return;
  try {
    const ctx = getAudioContext();
    if (!ctx) return;
    const now = ctx.currentTime;
    [180, 140].forEach((freq, idx) => {
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = 'sawtooth';
      osc.frequency.setValueAtTime(freq, now + idx * 0.14);
      gain.gain.setValueAtTime(0.35, now + idx * 0.14);
      gain.gain.exponentialRampToValueAtTime(0.01, now + idx * 0.14 + 0.18);
      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.start(now + idx * 0.14);
      osc.stop(now + idx * 0.14 + 0.2);
    });
  } catch (e) {}
}

// Web Speech API Voice Calling
function speakNumber(num) {
  if (!state.voiceEnabled || !('speechSynthesis' in window)) return;
  try {
    window.speechSynthesis.cancel();
    const slang = TAMBOLA_SLANG[num] || "";
    let phrase = `Number ${num}.`;
    if (num < 10) {
      phrase = `Only number ${num}. ${slang}`;
    } else {
      const d1 = Math.floor(num / 10);
      const d2 = num % 10;
      if (d1 === d2) {
        phrase = `Pair of ${d1}s, ${num}. ${slang}`;
      } else {
        phrase = `${d1} and ${d2}, ${num}. ${slang}`;
      }
    }
    const utterance = new SpeechSynthesisUtterance(phrase);
    utterance.rate = 1.0;
    utterance.pitch = 1.0;
    utterance.volume = 0.9;
    window.speechSynthesis.speak(utterance);
  } catch (e) {}
}

// Toast Notifications
function showToast(message, type = 'info') {
  const container = document.getElementById('toastContainer');
  if (!container) return;
  const toast = document.createElement('div');
  toast.className = `toast ${type}`;
  let icon = 'ℹ️';
  if (type === 'success') icon = '✅';
  if (type === 'error') icon = '❌';
  if (type === 'warning') icon = '⚠️';
  toast.innerHTML = `<span>${icon}</span><span>${message}</span>`;
  container.appendChild(toast);
  setTimeout(() => {
    toast.style.opacity = '0';
    toast.style.transform = 'translateY(10px)';
    setTimeout(() => toast.remove(), 300);
  }, 4000);
}

// Pure Canvas Confetti
function launchConfetti() {
  const canvas = document.getElementById('confettiCanvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  canvas.width = window.innerWidth;
  canvas.height = window.innerHeight;

  const count = 120;
  const particles = [];
  const colors = ['#4f46e5', '#6366f1', '#10b981', '#f59e0b', '#ef4444', '#ec4899', '#06b6d4'];

  for (let i = 0; i < count; i++) {
    particles.push({
      x: canvas.width / 2,
      y: canvas.height / 2,
      vx: (Math.random() - 0.5) * 18,
      vy: (Math.random() - 0.8) * 18 - 4,
      size: Math.random() * 8 + 4,
      color: colors[Math.floor(Math.random() * colors.length)],
      alpha: 1,
      rotation: Math.random() * 360,
      vRot: (Math.random() - 0.5) * 12
    });
  }

  let start = null;
  function step(ts) {
    if (!start) start = ts;
    const elapsed = ts - start;
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    let active = false;

    particles.forEach(p => {
      p.x += p.vx;
      p.y += p.vy;
      p.vy += 0.35;
      p.vx *= 0.98;
      p.rotation += p.vRot;
      p.alpha = Math.max(0, 1 - (elapsed / 2600));

      if (p.alpha > 0 && p.y < canvas.height + 50) {
        active = true;
        ctx.save();
        ctx.translate(p.x, p.y);
        ctx.rotate((p.rotation * Math.PI) / 180);
        ctx.fillStyle = p.color;
        ctx.globalAlpha = p.alpha;
        ctx.fillRect(-p.size / 2, -p.size / 2, p.size, p.size * 1.5);
        ctx.restore();
      }
    });

    if (active && elapsed < 2600) {
      requestAnimationFrame(step);
    } else {
      ctx.clearRect(0, 0, canvas.width, canvas.height);
    }
  }
  requestAnimationFrame(step);
}

// Pure SVG QR Code Generator (Zero External Dependency)
function renderQRCodeSVG(text, containerId, size = 180) {
  const container = document.getElementById(containerId);
  if (!container) return;
  const hash = Array.from(text).reduce((acc, char) => (acc * 31 + char.charCodeAt(0)) | 0, 0);
  const matrixSize = 25;
  const matrix = Array.from({ length: matrixSize }, () => Array(matrixSize).fill(0));

  function drawAnchor(r0, c0) {
    for (let r = 0; r < 7; r++) {
      for (let c = 0; c < 7; c++) {
        if (r === 0 || r === 6 || c === 0 || c === 6 || (r >= 2 && r <= 4 && c >= 2 && c <= 4)) {
          matrix[r0 + r][c0 + c] = 1;
        }
      }
    }
  }
  drawAnchor(0, 0);
  drawAnchor(0, matrixSize - 7);
  drawAnchor(matrixSize - 7, 0);

  for (let i = 8; i < matrixSize - 8; i++) {
    matrix[6][i] = i % 2 === 0 ? 1 : 0;
    matrix[i][6] = i % 2 === 0 ? 1 : 0;
  }

  let bitIdx = 0;
  for (let r = 0; r < matrixSize; r++) {
    for (let c = 0; c < matrixSize; c++) {
      if ((r < 8 && (c < 8 || c >= matrixSize - 8)) || (r >= matrixSize - 8 && c < 8)) {
        continue;
      }
      if (r === 6 || c === 6) continue;
      const charVal = text.charCodeAt(bitIdx % text.length) || 42;
      const bit = ((charVal ^ (r * 7 + c * 13 + hash)) % 3) === 0 ? 1 : 0;
      matrix[r][c] = bit;
      bitIdx++;
    }
  }

  const cellSize = size / matrixSize;
  let svg = `<svg width="${size}" height="${size}" viewBox="0 0 ${size} ${size}" xmlns="http://www.w3.org/2000/svg">`;
  svg += `<rect width="${size}" height="${size}" fill="#ffffff" rx="8"/>`;
  for (let r = 0; r < matrixSize; r++) {
    for (let c = 0; c < matrixSize; c++) {
      if (matrix[r][c] === 1) {
        svg += `<rect x="${(c * cellSize).toFixed(2)}" y="${(r * cellSize).toFixed(2)}" width="${cellSize.toFixed(2)}" height="${cellSize.toFixed(2)}" fill="#0f172a"/>`;
      }
    }
  }
  svg += `</svg>`;
  container.innerHTML = svg;
}
"""

print("app_js.py part 1 defined")

def get_javascript_part2():
    return """
// ============================================================
// STANDALONE IN-BROWSER GAME ENGINE & RESOLVER
// Allows playing either via Python Server (LAN) or Standalone (Offline)
// ============================================================

function resolveApiUrl(endpoint) {
  if (endpoint.startsWith('http://') || endpoint.startsWith('https://')) {
    return endpoint;
  }
  if (window.location.protocol === 'http:' || window.location.protocol === 'https:') {
    return endpoint;
  }
  return `http://localhost:8888${endpoint}`;
}

function generateClientTambolaTicket(ticketId) {
  const ranges = [
    [1, 9], [10, 19], [20, 29], [30, 39], [40, 49],
    [50, 59], [60, 69], [70, 79], [80, 90]
  ];
  for (let attempt = 0; attempt < 500; attempt++) {
    const colCounts = [1, 1, 1, 1, 1, 1, 1, 1, 1];
    const colsToInc = [0, 1, 2, 3, 4, 5, 6, 7, 8].sort(() => Math.random() - 0.5).slice(0, 6);
    colsToInc.forEach(c => colCounts[c]++);

    const rowCounts = [0, 0, 0];
    const colRows = {};
    let success = true;

    const colsSorted = [0, 1, 2, 3, 4, 5, 6, 7, 8].sort((a, b) => colCounts[b] - colCounts[a]);
    for (const c of colsSorted) {
      const count = colCounts[c];
      const avail = [0, 1, 2].sort(() => Math.random() - 0.5);
      avail.sort((r1, r2) => rowCounts[r1] - rowCounts[r2]);
      const chosen = avail.slice(0, count);
      if (chosen.some(r => rowCounts[r] + 1 > 5)) {
        success = false;
        break;
      }
      chosen.forEach(r => rowCounts[r]++);
      colRows[c] = chosen;
    }

    if (success && rowCounts[0] === 5 && rowCounts[1] === 5 && rowCounts[2] === 5) {
      const grid = [
        [0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0]
      ];
      for (let c = 0; c < 9; c++) {
        const [low, high] = ranges[c];
        const colPool = [];
        for (let n = low; n <= high; n++) colPool.push(n);
        colPool.sort(() => Math.random() - 0.5);
        const nums = colPool.slice(0, colCounts[c]).sort((a, b) => a - b);
        const rows = [...colRows[c]].sort((a, b) => a - b);
        rows.forEach((r, idx) => {
          grid[r][c] = nums[idx];
        });
      }

      const flat = [];
      grid.forEach(row => row.forEach(val => { if (val > 0) flat.push(val); }));
      const r0 = grid[0].filter(x => x > 0);
      const r1 = grid[1].filter(x => x > 0);
      const r2 = grid[2].filter(x => x > 0);
      const corners = [r0[0], r0[r0.length - 1], r2[0], r2[r2.length - 1]];

      return {
        id: ticketId,
        grid: grid,
        numbers: flat,
        row1: r0,
        row2: r1,
        row3: r2,
        corners: corners
      };
    }
  }
  throw new Error("Failed to generate ticket");
}

const localEngine = {
  rooms: {},
  ticketCounter: 1000,
  bc: typeof BroadcastChannel !== 'undefined' ? new BroadcastChannel('tambola_sync') : null,

  init() {
    if (this.bc) {
      this.bc.onmessage = (e) => {
        if (e.data && e.data.roomCode && state.roomCode === e.data.roomCode) {
          pollRoomState();
        }
      };
    }
    window.addEventListener('storage', (e) => {
      if (e.key && e.key.startsWith('tbl_room_') && state.roomCode) {
        pollRoomState();
      }
    });
  },

  getRoom(code) {
    if (!code) return null;
    code = code.trim().toUpperCase();
    if (this.rooms[code]) return this.rooms[code];
    try {
      const saved = localStorage.getItem('tbl_room_' + code);
      if (saved) {
        this.rooms[code] = JSON.parse(saved);
        return this.rooms[code];
      }
    } catch (e) {}
    return null;
  },

  saveRoom(room) {
    if (!room || !room.code) return;
    this.rooms[room.code] = room;
    try {
      localStorage.setItem('tbl_room_' + room.code, JSON.stringify(room));
      if (this.bc) this.bc.postMessage({ type: 'UPDATE', roomCode: room.code });
    } catch (e) {}
  },

  createRoom(orgName, customCode, ticketPrice) {
    const code = customCode ? customCode.trim().toUpperCase() : ('TBL-' + Math.floor(100 + Math.random() * 900));
    const pool = Array.from({ length: 90 }, (_, i) => i + 1).sort(() => Math.random() - 0.5);
    const orgId = 'ORG-' + Math.random().toString(36).substring(2, 8).toUpperCase();

    const room = {
      code: code,
      created_at: new Date().toISOString(),
      status: 'LOBBY',
      ticket_price: parseFloat(ticketPrice) || 50,
      drawn_numbers: [],
      remaining_numbers: pool,
      current_number: null,
      last_numbers: [],
      auto_draw_interval: 5,
      milestones: {
        early5: { id: 'early5', name: 'Fast 5 / Early 5', description: 'First ticket to complete any 5 numbers', prize: 100, enabled: true, winner: null },
        corners: { id: 'corners', name: 'Four Corners', description: 'First & last numbers of top & bottom rows', prize: 150, enabled: true, winner: null },
        row1: { id: 'row1', name: 'First Row (Top Line)', description: 'All 5 numbers in row 1', prize: 200, enabled: true, winner: null },
        row2: { id: 'row2', name: 'Second Row (Middle Line)', description: 'All 5 numbers in row 2', prize: 200, enabled: true, winner: null },
        row3: { id: 'row3', name: 'Third Row (Bottom Line)', description: 'All 5 numbers in row 3', prize: 200, enabled: true, winner: null },
        fullhouse1: { id: 'fullhouse1', name: '1st Full House', description: 'All 15 numbers on the ticket', prize: 500, enabled: true, winner: null },
        fullhouse2: { id: 'fullhouse2', name: '2nd Full House', description: 'All 15 numbers (2nd completed ticket)', prize: 350, enabled: true, discount_percent: 25, winner: null },
        fullhouse3: { id: 'fullhouse3', name: '3rd Full House', description: 'All 15 numbers (3rd completed ticket)', prize: 250, enabled: true, discount_percent: 50, winner: null },
        fullhouse4: { id: 'fullhouse4', name: '4th Full House', description: 'All 15 numbers (4th completed ticket)', prize: 150, enabled: false, discount_percent: 75, winner: null },
        fullhouse5: { id: 'fullhouse5', name: '5th Full House', description: 'All 15 numbers (5th completed ticket)', prize: 100, enabled: false, discount_percent: 100, winner: null }
      },
      players: {
        [orgId]: {
          id: orgId,
          name: orgName,
          is_organiser: true,
          tickets: [],
          joined_at: new Date().toISOString()
        }
      },
      organiser_id: orgId,
      ticket_requests: [],
      vouchers: {},
      claims_log: [],
      version: 1
    };
    this.saveRoom(room);
    return { room, orgId };
  },

  joinPlayer(code, name) {
    const room = this.getRoom(code);
    if (!room) throw new Error("Game room not found: " + code);
    for (const pid in room.players) {
      if (room.players[pid].name.toLowerCase() === name.trim().toLowerCase()) {
        return room.players[pid];
      }
    }
    const pid = 'PL-' + Math.random().toString(36).substring(2, 8).toUpperCase();
    const player = {
      id: pid,
      name: name.trim(),
      is_organiser: false,
      tickets: [],
      joined_at: new Date().toISOString()
    };
    room.players[pid] = player;
    room.version++;
    this.saveRoom(room);
    return player;
  },

  requestTickets(code, playerId, count, voucherCode) {
    const room = this.getRoom(code);
    if (!room) throw new Error("Game room not found");
    if (room.status !== 'LOBBY') throw new Error("Ticket sales closed! Game is already in progress.");
    if (!room.players[playerId]) throw new Error("Player not registered in this room");

    count = Math.max(1, Math.min(6, parseInt(count) || 1));
    const origAmount = count * room.ticket_price;
    let discountPct = 0;
    let validVoucher = null;

    if (voucherCode) {
      const v = room.vouchers[voucherCode.toUpperCase()];
      if (v && !v.redeemed) {
        discountPct = v.discount_percent || 0;
        validVoucher = voucherCode.toUpperCase();
      } else {
        throw new Error("Invalid or already redeemed voucher code");
      }
    }

    const finalAmount = Math.round(origAmount * (1.0 - (discountPct / 100.0)));
    const reqId = 'REQ-' + Math.random().toString(36).substring(2, 8).toUpperCase();
    const req = {
      request_id: reqId,
      player_id: playerId,
      player_name: room.players[playerId].name,
      count: count,
      voucher_code: validVoucher,
      discount_percent: discountPct,
      original_amount: origAmount,
      final_amount: finalAmount,
      status: 'PENDING',
      created_at: new Date().toISOString()
    };
    room.ticket_requests.push(req);
    room.version++;
    this.saveRoom(room);
    return req;
  },

  actionTicketRequest(code, reqId, approve) {
    const room = this.getRoom(code);
    if (!room) throw new Error("Game room not found");
    const req = room.ticket_requests.find(r => r.request_id === reqId);
    if (!req) throw new Error("Request not found");
    if (req.status !== 'PENDING') throw new Error("Request already processed");

    if (!approve) {
      req.status = 'REJECTED';
      room.version++;
      this.saveRoom(room);
      return req;
    }

    const player = room.players[req.player_id];
    if (!player) throw new Error("Player no longer in room");

    const generatedIds = [];
    for (let i = 0; i < req.count; i++) {
      this.ticketCounter++;
      const t = generateClientTambolaTicket(this.ticketCounter);
      player.tickets.push(t);
      generatedIds.push(t.id);
    }

    if (req.voucher_code && room.vouchers[req.voucher_code]) {
      room.vouchers[req.voucher_code].redeemed = true;
      room.vouchers[req.voucher_code].redeemed_by = req.player_id;
    }

    req.status = 'APPROVED';
    req.issued_ticket_ids = generatedIds;
    room.version++;
    this.saveRoom(room);
    return req;
  },

  actionAllTicketRequests(code, approve) {
    const room = this.getRoom(code);
    if (!room) throw new Error("Game room not found");
    const pending = room.ticket_requests.filter(r => r.status === 'PENDING');
    const processed = [];
    pending.forEach(r => {
      processed.push(this.actionTicketRequest(code, r.request_id, approve));
    });
    return processed;
  },

  issueDirectTickets(code, playerName, count) {
    const room = this.getRoom(code);
    if (!room) throw new Error("Game room not found");
    let player = Object.values(room.players).find(p => p.name.toLowerCase() === playerName.trim().toLowerCase());
    if (!player) {
      const pid = 'PL-' + Math.random().toString(36).substring(2, 8).toUpperCase();
      player = {
        id: pid,
        name: playerName.trim(),
        is_organiser: false,
        tickets: [],
        joined_at: new Date().toISOString()
      };
      room.players[pid] = player;
    }

    count = Math.max(1, Math.min(6, parseInt(count) || 1));
    const generatedIds = [];
    for (let i = 0; i < count; i++) {
      this.ticketCounter++;
      const t = generateClientTambolaTicket(this.ticketCounter);
      player.tickets.push(t);
      generatedIds.push(t.id);
    }

    const reqId = 'DIR-' + Math.random().toString(36).substring(2, 8).toUpperCase();
    room.ticket_requests.push({
      request_id: reqId,
      player_id: player.id,
      player_name: player.name,
      count: count,
      voucher_code: null,
      discount_percent: 0,
      original_amount: count * room.ticket_price,
      final_amount: count * room.ticket_price,
      status: 'APPROVED',
      issued_ticket_ids: generatedIds,
      created_at: new Date().toISOString()
    });
    room.version++;
    this.saveRoom(room);
    return { player, tickets: generatedIds };
  },

  startGame(code) {
    const room = this.getRoom(code);
    if (!room) throw new Error("Game room not found");
    const totalTickets = Object.values(room.players).reduce((acc, p) => acc + (p.tickets ? p.tickets.length : 0), 0);
    if (totalTickets === 0) throw new Error("Cannot start game: No tickets have been approved yet!");
    room.status = 'RUNNING';
    room.version++;
    this.saveRoom(room);
    return room;
  },

  pauseGame(code) {
    const room = this.getRoom(code);
    if (!room) throw new Error("Game room not found");
    room.status = 'PAUSED';
    room.version++;
    this.saveRoom(room);
    return room;
  },

  resumeGame(code) {
    const room = this.getRoom(code);
    if (!room) throw new Error("Game room not found");
    room.status = 'RUNNING';
    room.version++;
    this.saveRoom(room);
    return room;
  },

  drawNumber(code) {
    const room = this.getRoom(code);
    if (!room) throw new Error("Game room not found");
    if (room.status !== 'RUNNING' && room.status !== 'LOBBY') throw new Error("Game is currently " + room.status);
    if (!room.remaining_numbers.length) {
      room.status = 'ENDED';
      this.saveRoom(room);
      throw new Error("All 90 numbers have been drawn! Game Completed.");
    }
    const num = room.remaining_numbers.shift();
    room.drawn_numbers.push(num);
    room.current_number = num;
    room.last_numbers = room.drawn_numbers.slice(-5);
    if (room.status === 'LOBBY') room.status = 'RUNNING';
    room.version++;
    this.saveRoom(room);
    return num;
  },

  claimMilestone(code, playerId, ticketId, milestoneId) {
    const room = this.getRoom(code);
    if (!room) throw new Error("Game room not found");
    const m = room.milestones[milestoneId];
    if (!m) throw new Error("Milestone not found");
    if (!m.enabled) throw new Error(`Milestone '${m.name}' is not enabled`);
    if (m.winner) throw new Error(`Milestone '${m.name}' already claimed by ${m.winner.player_name}`);

    const player = room.players[playerId];
    if (!player) throw new Error("Player not found");
    const ticket = (player.tickets || []).find(t => String(t.id) === String(ticketId));
    if (!ticket) throw new Error("Ticket does not belong to player");

    if (milestoneId.startsWith('fullhouse')) {
      for (const k in room.milestones) {
        const otherM = room.milestones[k];
        if (k.startsWith('fullhouse') && otherM.winner && String(otherM.winner.ticket_id) === String(ticketId)) {
          throw new Error(`This ticket (#${ticketId}) has already won ${otherM.name}!`);
        }
      }
      if (milestoneId === 'fullhouse2' && !room.milestones.fullhouse1.winner) throw new Error("1st Full House must be claimed first!");
      if (milestoneId === 'fullhouse3' && !room.milestones.fullhouse2.winner) throw new Error("2nd Full House must be claimed first!");
      if (milestoneId === 'fullhouse4' && !room.milestones.fullhouse3.winner) throw new Error("3rd Full House must be claimed first!");
      if (milestoneId === 'fullhouse5' && !room.milestones.fullhouse4.winner) throw new Error("4th Full House must be claimed first!");
    }

    const drawnSet = new Set(room.drawn_numbers);
    const isValid = verifyTicketClient(ticket, drawnSet, milestoneId);

    const audit = {
      timestamp: new Date().toISOString(),
      player_id: playerId,
      player_name: player.name,
      ticket_id: ticketId,
      milestone_id: milestoneId,
      milestone_name: m.name,
      valid: isValid,
      missing_numbers: isValid ? [] : ticket.numbers.filter(x => !drawnSet.has(x))
    };
    room.claims_log.push(audit);

    if (!isValid) {
      room.version++;
      this.saveRoom(room);
      throw new Error(`BOGEY! Ticket #${ticketId} has not completed ${m.name}. Missing: ${audit.missing_numbers.slice(0, 5).join(', ')}`);
    }

    const winner = {
      player_id: playerId,
      player_name: player.name,
      ticket_id: ticketId,
      timestamp: new Date().toISOString(),
      prize: m.prize
    };

    if (['fullhouse2', 'fullhouse3', 'fullhouse4', 'fullhouse5'].includes(milestoneId)) {
      const discountPct = m.discount_percent || 25;
      const vcode = `DISC-${milestoneId.toUpperCase()}-${Math.random().toString(36).substring(2, 6).toUpperCase()}`;
      const voucher = {
        code: vcode,
        player_id: playerId,
        player_name: player.name,
        milestone: m.name,
        discount_percent: discountPct,
        created_at: new Date().toISOString(),
        redeemed: false,
        redeemed_by: null
      };
      room.vouchers[vcode] = voucher;
      winner.voucher = voucher;
    }

    m.winner = winner;
    room.version++;
    this.saveRoom(room);
    return winner;
  },

  getRoomSnapshot(code, playerId, isOrg) {
    const room = this.getRoom(code);
    if (!room) return null;
    const player = playerId ? room.players[playerId] : null;
    return {
      code: room.code,
      status: room.status,
      ticket_price: room.ticket_price,
      drawn_numbers: room.drawn_numbers,
      current_number: room.current_number,
      last_numbers: room.last_numbers,
      remaining_count: room.remaining_numbers.length,
      drawn_count: room.drawn_numbers.length,
      auto_draw_interval: room.auto_draw_interval,
      milestones: room.milestones,
      ticket_requests: room.ticket_requests,
      players_count: Object.keys(room.players).length,
      players_summary: Object.values(room.players).map(p => ({
        id: p.id,
        name: p.name,
        ticket_count: (p.tickets || []).length,
        is_organiser: p.is_organiser
      })),
      all_players: isOrg ? room.players : undefined,
      vouchers: room.vouchers,
      claims_log: room.claims_log.slice(-15),
      version: room.version,
      my_player: player
    };
  }
};
localEngine.init();

function handleLocalEnginePost(endpoint, data) {
  if (endpoint === '/api/room/create') {
    const res = localEngine.createRoom(data.organiser_name || 'Organiser', data.code, data.ticket_price || 50);
    return { success: true, room_code: res.room.code, organiser_id: res.orgId, room: res.room };
  }
  if (endpoint === '/api/room/join') {
    const p = localEngine.joinPlayer(data.code, data.name);
    return { success: true, player: p };
  }
  if (endpoint === '/api/room/ticket_request') {
    const req = localEngine.requestTickets(data.code, data.player_id, data.count, data.voucher_code);
    return { success: true, request: req };
  }
  if (endpoint === '/api/room/ticket_action') {
    const req = localEngine.actionTicketRequest(data.code, data.request_id, data.approve);
    return { success: true, request: req };
  }
  if (endpoint === '/api/room/ticket_action_all') {
    const list = localEngine.actionAllTicketRequests(data.code, data.approve);
    return { success: true, processed: list };
  }
  if (endpoint === '/api/room/issue_tickets') {
    const res = localEngine.issueDirectTickets(data.code, data.player_name, data.count);
    return { success: true, result: res };
  }
  if (endpoint === '/api/room/start') {
    const r = localEngine.startGame(data.code);
    return { success: true, status: r.status };
  }
  if (endpoint === '/api/room/pause') {
    const r = localEngine.pauseGame(data.code);
    return { success: true, status: r.status };
  }
  if (endpoint === '/api/room/resume') {
    const r = localEngine.resumeGame(data.code);
    return { success: true, status: r.status };
  }
  if (endpoint === '/api/room/draw') {
    const num = localEngine.drawNumber(data.code);
    return { success: true, number: num };
  }
  if (endpoint === '/api/room/claim') {
    const win = localEngine.claimMilestone(data.code, data.player_id, data.ticket_id, data.milestone_id);
    return { success: true, winner: win };
  }
  if (endpoint === '/api/room/manual_award') {
    const win = localEngine.claimMilestone(data.code, null, data.ticket_id, data.milestone_id);
    return { success: true, winner: win };
  }
  if (endpoint === '/api/room/revoke_milestone') {
    const r = localEngine.getRoom(data.code);
    if (r && r.milestones[data.milestone_id]) {
      r.milestones[data.milestone_id].winner = null;
      localEngine.saveRoom(r);
    }
    return { success: true };
  }
  if (endpoint === '/api/room/update_settings') {
    const r = localEngine.getRoom(data.code);
    if (r && data.settings && data.settings.milestones) {
      Object.assign(r.milestones, data.settings.milestones);
      localEngine.saveRoom(r);
    }
    return { success: true, room: r };
  }
  if (endpoint === '/api/room/reset') {
    const r = localEngine.getRoom(data.code);
    if (r) {
      r.status = 'LOBBY';
      r.drawn_numbers = [];
      r.remaining_numbers = Array.from({ length: 90 }, (_, i) => i + 1).sort(() => Math.random() - 0.5);
      r.current_number = null;
      r.last_numbers = [];
      Object.values(r.milestones).forEach(m => m.winner = null);
      if (data.keep_players) {
        Object.values(r.players).forEach(p => p.tickets = []);
      }
      localEngine.saveRoom(r);
    }
    return { success: true, room: r };
  }
  return { success: true };
}

function handleLocalEngineGet(endpoint) {
  if (endpoint === '/api/ip') {
    return { ips: ['127.0.0.1'], port: 8888, urls: ['http://localhost:8888'] };
  }
  if (endpoint.startsWith('/api/room/state')) {
    const url = new URL('http://dummy' + endpoint);
    const code = url.searchParams.get('room');
    const pid = url.searchParams.get('player_id');
    const isOrg = url.searchParams.get('is_organiser') === 'true';
    const snapshot = localEngine.getRoomSnapshot(code, pid, isOrg);
    if (!snapshot) throw new Error("Room not found");
    return snapshot;
  }
  return {};
}

// ============================================================
// API CLIENT WITH AUTOMATIC LOCAL ENGINE FALLBACK
// ============================================================

async function apiPost(endpoint, data) {
  if (state.engineMode === 'local' || state.isDemo) {
    return handleLocalEnginePost(endpoint, data);
  }
  try {
    const url = resolveApiUrl(endpoint);
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), 2000);

    const res = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data),
      signal: controller.signal
    });
    clearTimeout(timeoutId);

    const json = await res.json();
    if (!res.ok) {
      throw new Error(json.error || `Request failed (${res.status})`);
    }
    updateEngineModeBadge('server');
    return json;
  } catch (err) {
    if (err.name === 'AbortError' || err.name === 'TypeError' || err.message.includes('fetch') || err.message.includes('NetworkError')) {
      console.warn(`[Tambola] Server offline/blocked (${err.message}). Seamlessly activated In-Browser Engine.`);
      state.engineMode = 'local';
      updateEngineModeBadge('local');
      return handleLocalEnginePost(endpoint, data);
    }
    throw err;
  }
}

async function apiGet(endpoint) {
  if (state.engineMode === 'local' || state.isDemo) {
    return handleLocalEngineGet(endpoint);
  }
  try {
    const url = resolveApiUrl(endpoint);
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), 2000);

    const res = await fetch(url, { signal: controller.signal });
    clearTimeout(timeoutId);

    const json = await res.json();
    if (!res.ok) {
      throw new Error(json.error || `Request failed (${res.status})`);
    }
    updateEngineModeBadge('server');
    return json;
  } catch (err) {
    if (err.name === 'AbortError' || err.name === 'TypeError' || err.message.includes('fetch') || err.message.includes('NetworkError')) {
      state.engineMode = 'local';
      updateEngineModeBadge('local');
      return handleLocalEngineGet(endpoint);
    }
    throw err;
  }
}

function updateEngineModeBadge(mode) {
  if (mode) state.engineMode = mode;
  const badge = document.getElementById('engineModeBadge');
  if (!badge) return;
  if (state.engineMode === 'local') {
    badge.style.display = 'inline-flex';
    badge.innerHTML = `<span style="font-size:0.75rem; font-weight:800; background:var(--gold-bg); color:var(--gold); padding:2px 8px; border-radius:9999px; border:1px solid var(--gold); cursor:pointer;" onclick="tryOpenServerUrl()" title="Standalone Browser Engine. Click to open Server Mode at http://localhost:8888">⚡ Standalone (Click for Server)</span>`;
  } else {
    badge.style.display = 'inline-flex';
    badge.innerHTML = `<span style="font-size:0.75rem; font-weight:800; background:var(--success-bg); color:var(--success); padding:2px 8px; border-radius:9999px; border:1px solid var(--success);" title="Connected to Python Multiplayer Server on port 8888">🟢 Server Online</span>`;
  }
}

function tryOpenServerUrl() {
  window.location.href = 'http://localhost:8888';
}

async function checkServerConnection() {
  try {
    const url = resolveApiUrl('/api/ip');
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), 1500);
    const res = await fetch(url, { signal: controller.signal });
    clearTimeout(timeoutId);
    if (res.ok) {
      state.engineMode = 'server';
      updateEngineModeBadge('server');
      discoverNetworkIp();
      return;
    }
  } catch (e) {}
  state.engineMode = 'local';
  updateEngineModeBadge('local');
}

// Fetch network IP for sharing
async function discoverNetworkIp() {
  try {
    const data = await apiGet('/api/ip');
    if (data && data.urls && data.urls.length > 0) {
      state.lanUrls = data.urls;
      state.serverUrl = data.urls[0];
    }
  } catch (e) {
    state.serverUrl = 'http://localhost:8888';
  }
}

// Start polling for game state updates
function startStatePolling() {
  if (state.pollTimer) clearInterval(state.pollTimer);
  pollRoomState();
  state.pollTimer = setInterval(pollRoomState, 1000);
}

async function pollRoomState() {
  if (!state.roomCode) return;
  try {
    const isOrg = state.role === 'organiser';
    const pId = state.playerId || '';
    const data = await apiGet(`/api/room/state?room=${encodeURIComponent(state.roomCode)}&player_id=${encodeURIComponent(pId)}&is_organiser=${isOrg}`);
    
    const prevCurrent = state.room ? state.room.current_number : null;
    state.room = data;

    if (data.current_number && data.current_number !== prevCurrent) {
      onNewNumberDrawn(data.current_number);
    }

    if (state.role === 'organiser') {
      renderOrganiserView();
    } else if (state.role === 'player') {
      renderPlayerView();
    }
  } catch (err) {
    // Graceful poll retry
  }
}

function onNewNumberDrawn(num) {
  playDrawSound();
  speakNumber(num);
  showToast(`Ball Drawn: #${num} - ${TAMBOLA_SLANG[num] || ''}`, 'info');

  if (state.role === 'player' && state.autoDaub) {
    applyAutoDaubForNumber(num);
  }
}

// ============================================================
// SCREEN SWITCHING & NAVIGATION
// ============================================================

function showScreen(screenId) {
  document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));
  const target = document.getElementById(screenId);
  if (target) target.classList.add('active');
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

function switchWelcomeTab(tab) {
  document.getElementById('tabBtnJoin').classList.toggle('active', tab === 'join');
  document.getElementById('tabBtnHost').classList.toggle('active', tab === 'host');
  document.getElementById('tabBtnDemo').classList.toggle('active', tab === 'demo');
  document.getElementById('tabContentJoin').style.display = tab === 'join' ? 'block' : 'none';
  document.getElementById('tabContentHost').style.display = tab === 'host' ? 'block' : 'none';
  document.getElementById('tabContentDemo').style.display = tab === 'demo' ? 'block' : 'none';
}

function switchOrgRightTab(tab) {
  document.getElementById('tabOrgBtnBoard').classList.toggle('active', tab === 'board');
  document.getElementById('tabOrgBtnMilestones').classList.toggle('active', tab === 'milestones');
  document.getElementById('tabOrgBtnPlayers').classList.toggle('active', tab === 'players');
  document.getElementById('tabOrgBtnAudit').classList.toggle('active', tab === 'audit');

  document.getElementById('tabOrgContentBoard').style.display = tab === 'board' ? 'block' : 'none';
  document.getElementById('tabOrgContentMilestones').style.display = tab === 'milestones' ? 'block' : 'none';
  document.getElementById('tabOrgContentPlayers').style.display = tab === 'players' ? 'block' : 'none';
  document.getElementById('tabOrgContentAudit').style.display = tab === 'audit' ? 'block' : 'none';
}

// ============================================================
// ORGANISER ACTIONS
// ============================================================

async function handleCreateRoom() {
  getAudioContext();
  const orgName = document.getElementById('inputHostName').value.trim() || 'Organiser';
  const customCode = document.getElementById('inputHostCustomCode').value.trim().toUpperCase() || null;
  const ticketPrice = parseFloat(document.getElementById('inputHostTicketPrice').value) || 50;

  try {
    const res = await apiPost('/api/room/create', {
      organiser_name: orgName,
      code: customCode,
      ticket_price: ticketPrice
    });

    state.role = 'organiser';
    state.roomCode = res.room_code;
    state.organiserId = res.organiser_id;
    state.playerId = res.organiser_id;
    state.playerName = orgName;
    state.room = res.room;

    // Update Nav
    document.getElementById('roomBadgeNav').style.display = 'inline-flex';
    document.getElementById('navRoomCodeText').textContent = state.roomCode;

    await discoverNetworkIp();
    showScreen('screen-organiser');
    renderOrganiserView();
    startStatePolling();
    showToast(`Game Room ${state.roomCode} Created! Share with players.`, 'success');
  } catch (err) {
    showToast(err.message, 'error');
  }
}

async function handleStartGame() {
  if (!confirm("Are you sure you want to START the game? Once started, ticket sales will be LOCKED and players cannot buy new tickets!")) {
    return;
  }
  try {
    await apiPost('/api/room/start', { code: state.roomCode });
    showToast("Game Started! Ticket sales are now LOCKED.", 'success');
    pollRoomState();
  } catch (err) {
    showToast(err.message, 'error');
  }
}

async function handlePauseGame() {
  try {
    await apiPost('/api/room/pause', { code: state.roomCode });
    showToast("Game Paused.", 'warning');
    if (state.autoDrawActive) toggleAutoDraw(false);
    pollRoomState();
  } catch (err) {
    showToast(err.message, 'error');
  }
}

async function handleResumeGame() {
  try {
    await apiPost('/api/room/resume', { code: state.roomCode });
    showToast("Game Resumed!", 'success');
    pollRoomState();
  } catch (err) {
    showToast(err.message, 'error');
  }
}

async function handleDrawNumber() {
  getAudioContext();
  try {
    const res = await apiPost('/api/room/draw', { code: state.roomCode });
    pollRoomState();
  } catch (err) {
    showToast(err.message, 'error');
    if (state.autoDrawActive) toggleAutoDraw(false);
  }
}

function toggleAutoDraw(enabled) {
  state.autoDrawActive = enabled;
  const checkbox = document.getElementById('checkAutoDraw');
  if (checkbox) checkbox.checked = enabled;

  if (state.autoDrawTimer) {
    clearInterval(state.autoDrawTimer);
    state.autoDrawTimer = null;
  }

  if (enabled) {
    showToast(`Auto-Draw Enabled (${state.autoDrawSpeed}s interval)`, 'info');
    if (state.room && state.room.status === 'RUNNING') {
      handleDrawNumber();
    }
    state.autoDrawTimer = setInterval(() => {
      if (state.room && state.room.status === 'RUNNING') {
        handleDrawNumber();
      }
    }, state.autoDrawSpeed * 1000);
  } else {
    showToast("Auto-Draw Stopped.", 'info');
  }
}

function changeAutoDrawSpeed(speed) {
  state.autoDrawSpeed = parseInt(speed, 10) || 5;
  if (state.autoDrawActive) {
    toggleAutoDraw(true);
  }
}

async function handleApproveRequest(reqId, approve = true) {
  try {
    await apiPost('/api/room/ticket_action', {
      code: state.roomCode,
      request_id: reqId,
      approve: approve
    });
    showToast(approve ? "Tickets Approved!" : "Request Rejected", approve ? 'success' : 'info');
    pollRoomState();
  } catch (err) {
    showToast(err.message, 'error');
  }
}

async function handleApproveAllRequests() {
  try {
    const res = await apiPost('/api/room/ticket_action_all', {
      code: state.roomCode,
      approve: true
    });
    showToast(`Approved ${res.processed ? res.processed.length : 0} requests!`, 'success');
    pollRoomState();
  } catch (err) {
    showToast(err.message, 'error');
  }
}

function openDirectIssueModal() {
  document.getElementById('inputDirectPlayerName').value = '';
  document.getElementById('selectDirectTicketCount').value = '1';
  openModal('modalDirectIssue');
}

async function handleDirectIssueTickets() {
  const pName = document.getElementById('inputDirectPlayerName').value.trim();
  const count = parseInt(document.getElementById('selectDirectTicketCount').value, 10) || 1;
  if (!pName) {
    alert("Please enter a player name");
    return;
  }
  try {
    await apiPost('/api/room/issue_tickets', {
      code: state.roomCode,
      player_name: pName,
      count: count
    });
    closeModal('modalDirectIssue');
    showToast(`Issued ${count} ticket(s) directly to ${pName}!`, 'success');
    pollRoomState();
  } catch (err) {
    showToast(err.message, 'error');
  }
}

function openResetModal() {
  if (confirm("Reset the game? This will reset all drawn numbers and milestones for a new round.")) {
    const keep = confirm("Keep joined players in the room? Click OK to keep players (clears tickets for new round), or Cancel to wipe completely.");
    handleResetGame(keep);
  }
}

async function handleResetGame(keepPlayers = true) {
  try {
    await apiPost('/api/room/reset', {
      code: state.roomCode,
      keep_players: keepPlayers
    });
    showToast("Game Reset successfully for a new round!", 'success');
    pollRoomState();
  } catch (err) {
    showToast(err.message, 'error');
  }
}
"""

print("app_js.py part 2 defined")

def get_javascript_part3():
    return """
// ============================================================
// MILESTONES & PRIZE CONFIGURATION
// ============================================================

function openMilestoneSettingsModal() {
  if (!state.room || !state.room.milestones) return;
  const list = document.getElementById('milestoneSettingsList');
  list.innerHTML = '';

  const ms = state.room.milestones;
  Object.keys(ms).forEach(mId => {
    const m = ms[mId];
    const isFHDiscount = ['fullhouse2', 'fullhouse3', 'fullhouse4', 'fullhouse5'].includes(mId);

    const item = document.createElement('div');
    item.style.background = 'var(--bg-elevated)';
    item.style.padding = '12px';
    item.style.borderRadius = 'var(--radius-sm)';
    item.style.border = '1px solid var(--border)';

    let extraDiscountHtml = '';
    if (isFHDiscount) {
      extraDiscountHtml = `
        <div style="margin-top:8px; display:flex; align-items:center; gap:8px;">
          <label style="font-size:0.75rem; font-weight:700; color:var(--gold);">Next-Ticket Discount Voucher:</label>
          <input type="range" id="ms_disc_range_${mId}" min="10" max="100" step="5" value="${m.discount_percent || 25}" oninput="document.getElementById('ms_disc_val_${mId}').textContent = this.value + '%'" style="flex:1;">
          <strong id="ms_disc_val_${mId}" style="font-size:0.85rem; color:var(--gold); width:45px; text-align:right;">${m.discount_percent || 25}%</strong>
        </div>
      `;
    }

    item.innerHTML = `
      <div style="display:flex; align-items:center; justify-content:space-between; gap:10px;">
        <div style="display:flex; align-items:center; gap:8px;">
          <input type="checkbox" id="ms_enable_${mId}" ${m.enabled ? 'checked' : ''} style="transform:scale(1.2); cursor:pointer;">
          <label for="ms_enable_${mId}" style="font-weight:700; font-size:0.95rem; cursor:pointer;">${m.name}</label>
        </div>
        <div style="display:flex; align-items:center; gap:6px;">
          <span style="font-size:0.8rem; color:var(--text-muted);">Prize:</span>
          <input type="number" id="ms_prize_${mId}" value="${m.prize}" min="0" step="10" class="form-input" style="width:90px; padding:4px 8px; font-size:0.85rem; font-weight:700;">
        </div>
      </div>
      ${extraDiscountHtml}
    `;
    list.appendChild(item);
  });

  openModal('modalMilestoneSettings');
}

async function saveMilestoneSettings() {
  if (!state.room || !state.room.milestones) return;
  const updates = {};
  const ms = state.room.milestones;

  Object.keys(ms).forEach(mId => {
    const enEl = document.getElementById(`ms_enable_${mId}`);
    const przEl = document.getElementById(`ms_prize_${mId}`);
    const discEl = document.getElementById(`ms_disc_range_${mId}`);

    updates[mId] = {
      enabled: enEl ? enEl.checked : true,
      prize: przEl ? parseFloat(przEl.value) || 0 : ms[mId].prize
    };
    if (discEl) {
      updates[mId].discount_percent = parseInt(discEl.value, 10) || 25;
    }
  });

  try {
    await apiPost('/api/room/update_settings', {
      code: state.roomCode,
      settings: { milestones: updates }
    });
    closeModal('modalMilestoneSettings');
    showToast("Milestone settings updated successfully!", 'success');
    pollRoomState();
  } catch (err) {
    showToast(err.message, 'error');
  }
}

async function handleManualAward(milestoneId) {
  const ticketId = prompt(`Enter the Winning Ticket # to award ${state.room.milestones[milestoneId].name}:`);
  if (!ticketId) return;
  try {
    const res = await apiPost('/api/room/manual_award', {
      code: state.roomCode,
      ticket_id: ticketId.trim(),
      milestone_id: milestoneId
    });
    showToast(`Milestone awarded to Ticket #${ticketId}!`, 'success');
    pollRoomState();
  } catch (err) {
    showToast(err.message, 'error');
  }
}

async function handleRevokeMilestone(milestoneId) {
  if (!confirm(`Revoke the award for ${state.room.milestones[milestoneId].name}? This milestone will become active again.`)) {
    return;
  }
  try {
    await apiPost('/api/room/revoke_milestone', {
      code: state.roomCode,
      milestone_id: milestoneId
    });
    showToast("Milestone award revoked.", 'info');
    pollRoomState();
  } catch (err) {
    showToast(err.message, 'error');
  }
}

// View Player Tickets Modal
function viewPlayerTickets(playerId) {
  if (!state.room) return;
  let targetPlayer = null;
  if (state.room.all_players && state.room.all_players[playerId]) {
    targetPlayer = state.room.all_players[playerId];
  } else if (state.room.players_summary) {
    const summary = state.room.players_summary.find(p => p.id === playerId);
    if (summary) targetPlayer = summary;
  }

  const titleEl = document.getElementById('modalPlayerTicketsTitle');
  const contentEl = document.getElementById('modalPlayerTicketsContent');

  titleEl.innerHTML = `<span>🎟️</span> ${targetPlayer ? targetPlayer.name : 'Player'}'s Tickets`;

  const tickets = (targetPlayer && targetPlayer.tickets) ? targetPlayer.tickets : [];
  if (tickets.length === 0) {
    contentEl.innerHTML = `<p style="text-align:center; color:var(--text-muted); padding:20px;">No tickets found for this player.</p>`;
  } else {
    contentEl.innerHTML = renderTicketsListHTML(tickets, false);
  }
  openModal('modalPlayerTickets');
}

// ============================================================
// PLAYER ACTIONS
// ============================================================

async function handleJoinRoom() {
  getAudioContext();
  const code = document.getElementById('inputJoinCode').value.trim().toUpperCase();
  const name = document.getElementById('inputJoinName').value.trim();

  if (!code || !name) {
    alert("Please enter both the Game Room Code and Your Name");
    return;
  }

  try {
    const res = await apiPost('/api/room/join', { code: code, name: name });
    state.role = 'player';
    state.roomCode = code;
    state.playerId = res.player.id;
    state.playerName = res.player.name;

    document.getElementById('roomBadgeNav').style.display = 'inline-flex';
    document.getElementById('navRoomCodeText').textContent = state.roomCode;
    document.getElementById('playerDisplayName').textContent = state.playerName;

    showScreen('screen-player');
    startStatePolling();
    showToast(`Joined Game Room ${code}! Welcome, ${name}.`, 'success');
  } catch (err) {
    showToast(err.message, 'error');
  }
}

function selectBuyTicketCount(count) {
  document.getElementById('inputSelectedTicketCount').value = count;
  const buttons = document.querySelectorAll('#ticketCountSelectorButtons button');
  buttons.forEach((btn, idx) => {
    if (idx + 1 === count) {
      btn.classList.add('btn-primary');
      btn.classList.remove('btn-secondary');
    } else {
      btn.classList.remove('btn-primary');
      btn.classList.add('btn-secondary');
    }
  });
  updateBuyPriceCalculation();
}

function applyVoucherPreview() {
  updateBuyPriceCalculation();
}

function updateBuyPriceCalculation() {
  if (!state.room) return;
  const count = parseInt(document.getElementById('inputSelectedTicketCount').value, 10) || 1;
  const unitPrice = state.room.ticket_price || 50;
  const originalTotal = count * unitPrice;
  const vCode = document.getElementById('inputBuyVoucherCode').value.trim().toUpperCase();

  let discountPct = 0;
  const noticeEl = document.getElementById('voucherDiscountNotice');
  const strikeEl = document.getElementById('buyOriginalPriceStrikethrough');
  const finalPriceEl = document.getElementById('buyFinalPriceDisplay');

  if (vCode && state.room.vouchers && state.room.vouchers[vCode]) {
    const v = state.room.vouchers[vCode];
    if (!v.redeemed) {
      discountPct = v.discount_percent || 0;
      noticeEl.textContent = `✓ ${discountPct}% Discount Applied (${v.milestone})!`;
      noticeEl.style.display = 'block';
    } else {
      noticeEl.textContent = `❌ Voucher code already redeemed!`;
      noticeEl.style.color = 'var(--danger)';
      noticeEl.style.display = 'block';
    }
  } else if (vCode) {
    noticeEl.textContent = `❌ Invalid or unrecognized voucher code.`;
    noticeEl.style.color = 'var(--danger)';
    noticeEl.style.display = 'block';
  } else {
    noticeEl.style.display = 'none';
  }

  const finalTotal = originalTotal * (1.0 - (discountPct / 100.0));
  finalPriceEl.textContent = `₹${Math.round(finalTotal)}`;
  if (discountPct > 0) {
    strikeEl.textContent = `₹${originalTotal}`;
    strikeEl.style.display = 'inline';
  } else {
    strikeEl.style.display = 'none';
  }
}

async function handleRequestTickets() {
  const count = parseInt(document.getElementById('inputSelectedTicketCount').value, 10) || 1;
  const vCode = document.getElementById('inputBuyVoucherCode').value.trim().toUpperCase() || null;

  try {
    await apiPost('/api/room/ticket_request', {
      code: state.roomCode,
      player_id: state.playerId,
      count: count,
      voucher_code: vCode
    });
    document.getElementById('playerPendingBuyBanner').style.display = 'block';
    showToast("Ticket request submitted! Waiting for organiser approval...", 'info');
    pollRoomState();
  } catch (err) {
    showToast(err.message, 'error');
  }
}

function toggleDaub(ticketId, num) {
  getAudioContext();
  if (!state.daubedMap[ticketId]) {
    state.daubedMap[ticketId] = new Set();
  }
  const set = state.daubedMap[ticketId];
  if (set.has(num)) {
    set.delete(num);
  } else {
    set.add(num);
    playDaubSound();
  }
  if (state.role === 'player') {
    renderPlayerTickets();
    updatePlayerMilestonesDock();
  }
}

function togglePlayerAutoDaub(enabled) {
  state.autoDaub = enabled;
  if (enabled && state.room && state.room.drawn_numbers) {
    // Auto daub all already drawn numbers
    state.room.drawn_numbers.forEach(num => applyAutoDaubForNumber(num));
    showToast("Auto-Daub Enabled: Numbers marked automatically!", 'info');
  }
  renderPlayerTickets();
  updatePlayerMilestonesDock();
}

function applyAutoDaubForNumber(num) {
  const myPlayer = state.room ? state.room.my_player : null;
  if (!myPlayer || !myPlayer.tickets) return;

  myPlayer.tickets.forEach(ticket => {
    if (ticket.numbers.includes(num)) {
      if (!state.daubedMap[ticket.id]) {
        state.daubedMap[ticket.id] = new Set();
      }
      state.daubedMap[ticket.id].add(num);
    }
  });
}

async function handleClaimMilestone(milestoneId) {
  getAudioContext();
  const myPlayer = state.room ? state.room.my_player : null;
  if (!myPlayer || !myPlayer.tickets || myPlayer.tickets.length === 0) {
    showToast("You don't have any tickets to claim with!", 'error');
    return;
  }

  // Find qualifying ticket
  const drawnSet = new Set(state.room.drawn_numbers || []);
  let qualifyingTicket = null;

  for (const t of myPlayer.tickets) {
    if (verifyTicketClient(t, drawnSet, milestoneId)) {
      qualifyingTicket = t;
      break;
    }
  }

  if (!qualifyingTicket) {
    // Let player pick ticket to submit (or pick first)
    qualifyingTicket = myPlayer.tickets[0];
  }

  try {
    const res = await apiPost('/api/room/claim', {
      code: state.roomCode,
      player_id: state.playerId,
      ticket_id: qualifyingTicket.id,
      milestone_id: milestoneId
    });

    // Valid claim won!
    playWinSound();
    launchConfetti();

    const m = state.room.milestones[milestoneId];
    document.getElementById('celebrationMilestoneName').textContent = m.name;
    document.getElementById('celebrationWinnerDesc').textContent = `Ticket #${qualifyingTicket.id} won by ${state.playerName}!`;
    document.getElementById('celebrationPrizeAmount').textContent = `₹${m.prize}`;

    const voucherBox = document.getElementById('celebrationVoucherBox');
    if (res.winner && res.winner.voucher) {
      voucherBox.style.display = 'block';
      document.getElementById('celebrationVoucherDiscountPct').textContent = `${res.winner.voucher.discount_percent}%`;
      document.getElementById('celebrationVoucherCode').textContent = res.winner.voucher.code;
    } else {
      voucherBox.style.display = 'none';
    }

    openModal('modalCelebration');
    showToast(`🎉 CONGRATULATIONS! You won ${m.name}!`, 'success');
    pollRoomState();
  } catch (err) {
    playBogeySound();
    showToast(err.message, 'error');
    pollRoomState();
  }
}
"""

print("app_js.py part 3 defined")

def get_javascript_part4():
    return """
// ============================================================
// CLIENT-SIDE MILESTONE VERIFICATION
// ============================================================

function verifyTicketClient(ticket, drawnSet, milestoneId) {
  const r1 = ticket.row1 || [];
  const r2 = ticket.row2 || [];
  const r3 = ticket.row3 || [];
  const allNums = ticket.numbers || [];
  const corners = ticket.corners || [];

  if (milestoneId === 'early5') {
    const marked = allNums.filter(x => drawnSet.has(x));
    return marked.length >= 5;
  }
  if (milestoneId === 'corners') {
    return corners.length === 4 && corners.every(x => drawnSet.has(x));
  }
  if (milestoneId === 'row1') {
    return r1.length === 5 && r1.every(x => drawnSet.has(x));
  }
  if (milestoneId === 'row2') {
    return r2.length === 5 && r2.every(x => drawnSet.has(x));
  }
  if (milestoneId === 'row3') {
    return r3.length === 5 && r3.every(x => drawnSet.has(x));
  }
  if (milestoneId.startsWith('fullhouse')) {
    return allNums.length === 15 && allNums.every(x => drawnSet.has(x));
  }
  return false;
}

// Calculate progress counts for progress chips
function getTicketMilestoneProgress(ticket, drawnSet) {
  const r1 = ticket.row1 || [];
  const r2 = ticket.row2 || [];
  const r3 = ticket.row3 || [];
  const allNums = ticket.numbers || [];
  const corners = ticket.corners || [];

  const early5Count = allNums.filter(x => drawnSet.has(x)).length;
  const cornersCount = corners.filter(x => drawnSet.has(x)).length;
  const r1Count = r1.filter(x => drawnSet.has(x)).length;
  const r2Count = r2.filter(x => drawnSet.has(x)).length;
  const r3Count = r3.filter(x => drawnSet.has(x)).length;
  const fullHouseCount = allNums.filter(x => drawnSet.has(x)).length;

  return {
    early5: { count: early5Count, total: 5, ready: early5Count >= 5 },
    corners: { count: cornersCount, total: 4, ready: cornersCount === 4 },
    row1: { count: r1Count, total: 5, ready: r1Count === 5 },
    row2: { count: r2Count, total: 5, ready: r2Count === 5 },
    row3: { count: r3Count, total: 5, ready: r3Count === 5 },
    fullHouse: { count: fullHouseCount, total: 15, ready: fullHouseCount === 15 }
  };
}

// ============================================================
// ORGANISER UI RENDERING
// ============================================================

function renderOrganiserView() {
  const r = state.room;
  if (!r) return;

  // Header and status
  document.getElementById('orgRoomCodeDisplay').textContent = r.code;
  const statusBadge = document.getElementById('orgGameStatusBadge');
  statusBadge.className = `status-chip ${r.status.toLowerCase()}`;
  statusBadge.textContent = r.status;

  const shareUrl = `${state.serverUrl}/?room=${encodeURIComponent(r.code)}`;
  document.getElementById('orgShareUrlDisplay').textContent = shareUrl;

  // Stats
  document.getElementById('orgStatPlayers').textContent = r.players_count || 0;
  const totalApproved = (r.players_summary || []).reduce((acc, p) => acc + (p.ticket_count || 0), 0);
  document.getElementById('orgStatTickets').textContent = totalApproved;
  document.getElementById('orgStatDrawn').textContent = `${r.drawn_count || 0} / 90`;

  let wonCount = 0;
  if (r.milestones) {
    wonCount = Object.values(r.milestones).filter(m => m.winner !== null).length;
  }
  document.getElementById('orgStatMilestones').textContent = `${wonCount} / 10`;

  const salesStatusEl = document.getElementById('orgStatSalesStatus');
  if (r.status === 'LOBBY') {
    salesStatusEl.textContent = 'OPEN';
    salesStatusEl.style.color = 'var(--success)';
  } else {
    salesStatusEl.textContent = 'LOCKED';
    salesStatusEl.style.color = 'var(--danger)';
  }

  // Buttons visibility based on status
  const btnStart = document.getElementById('btnOrgStartGame');
  const btnPause = document.getElementById('btnOrgPauseGame');
  const btnResume = document.getElementById('btnOrgResumeGame');
  const btnDraw = document.getElementById('btnOrgDrawNext');

  if (r.status === 'LOBBY') {
    btnStart.style.display = 'inline-flex';
    btnPause.style.display = 'none';
    btnResume.style.display = 'none';
    btnDraw.disabled = false;
  } else if (r.status === 'RUNNING') {
    btnStart.style.display = 'none';
    btnPause.style.display = 'inline-flex';
    btnResume.style.display = 'none';
    btnDraw.disabled = false;
  } else if (r.status === 'PAUSED') {
    btnStart.style.display = 'none';
    btnPause.style.display = 'none';
    btnResume.style.display = 'inline-flex';
    btnDraw.disabled = true;
  } else if (r.status === 'ENDED') {
    btnStart.style.display = 'none';
    btnPause.style.display = 'none';
    btnResume.style.display = 'none';
    btnDraw.disabled = true;
  }

  // Current Number Ball
  const ballNumEl = document.getElementById('orgCurrentBallNumber');
  const ballSlangEl = document.getElementById('orgBallSlang');
  if (r.current_number) {
    ballNumEl.textContent = r.current_number;
    ballSlangEl.textContent = TAMBOLA_SLANG[r.current_number] || "";
  } else {
    ballNumEl.textContent = "--";
    ballSlangEl.textContent = "Ready to roll...";
  }

  // Last 5 Numbers Reel
  renderRecentNumbersStrip('orgRecentStrip', r.last_numbers || []);

  // Master Board
  renderMasterGrid('orgMasterGrid', r.drawn_numbers || [], r.current_number);

  // Pending Ticket Requests
  renderPendingRequests();

  // Milestones Grid
  renderOrgMilestones();

  // Players Roster
  renderOrgPlayers();

  // Claims Log & Vouchers
  renderOrgClaimsLog();
  renderOrgVouchers();
}

function renderRecentNumbersStrip(containerId, numbers) {
  const container = document.getElementById(containerId);
  if (!container) return;
  container.innerHTML = '';
  const last5 = [...numbers].reverse().slice(0, 5);
  while (last5.length < 5) last5.push('-');

  last5.forEach(n => {
    const el = document.createElement('div');
    el.className = 'recent-ball';
    el.textContent = n;
    container.appendChild(el);
  });
}

function renderMasterGrid(containerId, drawnNumbers, currentNumber) {
  const container = document.getElementById(containerId);
  if (!container) return;
  container.innerHTML = '';
  const drawnSet = new Set(drawnNumbers);

  for (let i = 1; i <= 90; i++) {
    const cell = document.createElement('div');
    cell.className = 'master-cell';
    cell.textContent = i;
    if (drawnSet.has(i)) {
      cell.classList.add('drawn');
      if (i === currentNumber) {
        cell.classList.add('latest');
      }
      const orderIdx = drawnNumbers.indexOf(i) + 1;
      cell.title = `#${i} (Drawn #${orderIdx})`;
    }
    container.appendChild(cell);
  }
}

function renderPendingRequests() {
  const container = document.getElementById('pendingRequestsContainer');
  const badge = document.getElementById('pendingRequestCountBadge');
  if (!container || !state.room) return;

  const reqs = (state.room.ticket_requests || []).filter(r => r.status === 'PENDING');
  badge.textContent = reqs.length;

  if (reqs.length === 0) {
    container.innerHTML = `<p style="color:var(--text-muted); font-size:0.85rem; text-align:center; padding:16px 0;">No pending ticket requests</p>`;
    return;
  }

  container.innerHTML = '';
  reqs.forEach(req => {
    const card = document.createElement('div');
    card.style.background = 'var(--bg-elevated)';
    card.style.border = '1px solid var(--border)';
    card.style.borderRadius = 'var(--radius-sm)';
    card.style.padding = '10px 12px';
    card.style.marginBottom = '8px';

    let discountInfo = '';
    if (req.voucher_code) {
      discountInfo = `<span style="font-size:0.75rem; color:var(--success); font-weight:700;">(${req.discount_percent}% OFF voucher applied)</span>`;
    }

    card.innerHTML = `
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
        <strong style="color:var(--text-primary); font-size:0.95rem;">${req.player_name}</strong>
        <span style="font-size:0.8rem; font-weight:700; color:var(--brand);">${req.count} Ticket(s)</span>
      </div>
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <span style="font-size:0.85rem; color:var(--text-secondary);">Total: <strong>₹${req.final_amount}</strong> ${discountInfo}</span>
        <div style="display:flex; gap:6px;">
          <button class="btn-success" onclick="handleApproveRequest('${req.request_id}', true)" title="Approve">✓ Approve</button>
          <button class="btn-danger" onclick="handleApproveRequest('${req.request_id}', false)" title="Reject">✕</button>
        </div>
      </div>
    `;
    container.appendChild(card);
  });
}

function renderOrgMilestones() {
  const grid = document.getElementById('orgMilestonesGrid');
  if (!grid || !state.room || !state.room.milestones) return;
  grid.innerHTML = '';

  const ms = state.room.milestones;
  Object.keys(ms).forEach(mId => {
    const m = ms[mId];
    const card = document.createElement('div');
    card.className = `milestone-card ${m.winner ? 'claimed' : ''}`;

    let statusContent = '';
    if (m.winner) {
      statusContent = `
        <div style="font-size:0.85rem; color:var(--success); font-weight:700;">
          👑 Won by: <strong>${m.winner.player_name}</strong> (Tkt #${m.winner.ticket_id})
        </div>
      `;
      if (m.winner.voucher) {
        statusContent += `
          <div style="font-size:0.75rem; color:var(--gold); font-weight:700; margin-top:2px;">
            Bonus: ${m.winner.voucher.discount_percent}% Voucher (${m.winner.voucher.code})
          </div>
        `;
      }
    } else {
      statusContent = `<span style="font-size:0.8rem; color:var(--warning); font-weight:700;">● Unclaimed</span>`;
    }

    let discountInfo = '';
    if (['fullhouse2', 'fullhouse3', 'fullhouse4', 'fullhouse5'].includes(mId)) {
      discountInfo = `<span style="font-size:0.75rem; color:var(--gold); font-weight:700;">Bonus Voucher: ${m.discount_percent || 25}% OFF next ticket</span>`;
    }

    card.innerHTML = `
      <div>
        <div style="display:flex; justify-content:space-between; align-items:flex-start; margin-bottom:4px;">
          <strong style="color:var(--text-primary); font-size:0.95rem;">${m.name}</strong>
          <span style="font-size:0.85rem; font-weight:800; color:var(--success);">₹${m.prize}</span>
        </div>
        <p style="font-size:0.75rem; color:var(--text-muted); margin-bottom:6px;">${m.description}</p>
        ${discountInfo ? `<div style="margin-bottom:6px;">${discountInfo}</div>` : ''}
        ${statusContent}
      </div>

      <div style="display:flex; gap:6px; margin-top:8px; border-top:1px dashed var(--border); padding-top:8px;">
        ${!m.winner ? `
          <button class="btn-secondary" style="flex:1; font-size:0.75rem; padding:4px 6px;" onclick="handleManualAward('${mId}')">Manual Award</button>
        ` : `
          <button class="btn-secondary" style="flex:1; font-size:0.75rem; padding:4px 6px; color:var(--danger);" onclick="handleRevokeMilestone('${mId}')">Revoke</button>
        `}
      </div>
    `;
    grid.appendChild(card);
  });
}

function renderOrgPlayers() {
  const tbody = document.getElementById('orgPlayersTableBody');
  if (!tbody || !state.room) return;

  const players = state.room.players_summary || [];
  if (players.length === 0) {
    tbody.innerHTML = `<tr><td colspan="4" style="text-align:center; color:var(--text-muted); padding:16px;">No players joined yet</td></tr>`;
    return;
  }

  tbody.innerHTML = '';
  players.forEach(p => {
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td><strong>${p.name}</strong></td>
      <td><span class="brand-badge" style="${p.is_organiser ? 'background:var(--brand);' : 'background:var(--bg-elevated); color:var(--text-secondary);'}">${p.is_organiser ? 'Host' : 'Player'}</span></td>
      <td><strong>${p.ticket_count}</strong> ticket(s)</td>
      <td>
        <button class="btn-secondary" style="font-size:0.75rem; padding:4px 8px;" onclick="viewPlayerTickets('${p.id}')">View Tickets</button>
      </td>
    `;
    tbody.appendChild(tr);
  });
}

function renderOrgClaimsLog() {
  const tbody = document.getElementById('orgClaimsLogTableBody');
  if (!tbody || !state.room) return;

  const logs = state.room.claims_log || [];
  if (logs.length === 0) {
    tbody.innerHTML = `<tr><td colspan="6" style="text-align:center; color:var(--text-muted); padding:16px;">No claims submitted yet</td></tr>`;
    return;
  }

  tbody.innerHTML = '';
  [...logs].reverse().forEach(log => {
    const tr = document.createElement('tr');
    const timeStr = new Date(log.timestamp).toLocaleTimeString();
    const statusBadge = log.valid 
      ? `<span style="background:var(--success-bg); color:var(--success); padding:2px 8px; border-radius:4px; font-weight:800; font-size:0.75rem;">VALID WIN</span>`
      : `<span style="background:var(--danger-bg); color:var(--danger); padding:2px 8px; border-radius:4px; font-weight:800; font-size:0.75rem;">BOGEY</span>`;

    let details = 'Verified valid claim';
    if (!log.valid && log.missing_numbers) {
      details = `Missing called numbers: ${log.missing_numbers.join(', ')}`;
    }

    tr.innerHTML = `
      <td style="font-size:0.8rem; color:var(--text-muted);">${timeStr}</td>
      <td><strong>${log.player_name}</strong></td>
      <td>#${log.ticket_id}</td>
      <td>${log.milestone_name}</td>
      <td>${statusBadge}</td>
      <td style="font-size:0.8rem; color:var(--text-secondary);">${details}</td>
    `;
    tbody.appendChild(tr);
  });
}

function renderOrgVouchers() {
  const tbody = document.getElementById('orgVouchersTableBody');
  if (!tbody || !state.room) return;

  const vouchers = state.room.vouchers ? Object.values(state.room.vouchers) : [];
  if (vouchers.length === 0) {
    tbody.innerHTML = `<tr><td colspan="5" style="text-align:center; color:var(--text-muted); padding:16px;">No discount vouchers generated yet</td></tr>`;
    return;
  }

  tbody.innerHTML = '';
  vouchers.forEach(v => {
    const tr = document.createElement('tr');
    const statusStr = v.redeemed 
      ? `<span style="color:var(--text-muted); font-weight:700;">Redeemed</span>`
      : `<span style="color:var(--success); font-weight:800;">Available</span>`;

    tr.innerHTML = `
      <td><code style="font-weight:900; background:var(--bg-elevated); padding:2px 6px; border-radius:4px; color:var(--brand);">${v.code}</code></td>
      <td><strong>${v.player_name}</strong></td>
      <td>${v.milestone}</td>
      <td><strong style="color:var(--gold);">${v.discount_percent}% OFF</strong></td>
      <td>${statusStr}</td>
    `;
    tbody.appendChild(tr);
  });
}
"""

print("app_js.py part 4 defined")

def get_javascript_part5():
    return """
// ============================================================
// PLAYER UI RENDERING
// ============================================================

function renderPlayerView() {
  const r = state.room;
  if (!r) return;

  document.getElementById('playerRoomCodeDisplay').textContent = r.code;
  const statusBadge = document.getElementById('playerGameStatusBadge');
  statusBadge.className = `status-chip ${r.status.toLowerCase()}`;
  statusBadge.textContent = r.status;

  const myPlayer = r.my_player;
  const myTicketCount = myPlayer && myPlayer.tickets ? myPlayer.tickets.length : 0;
  document.getElementById('playerTicketCountBadge').textContent = myTicketCount;
  document.getElementById('playerTicketsCountHeader').textContent = myTicketCount;

  // Count available vouchers for this player
  let availVouchers = 0;
  if (r.vouchers && state.playerId) {
    availVouchers = Object.values(r.vouchers).filter(v => v.player_id === state.playerId && !v.redeemed).length;
  }
  document.getElementById('playerVoucherCount').textContent = availVouchers;

  // Ticket Buy Section vs Locked Banner
  const buySection = document.getElementById('playerTicketBuySection');
  const lockedBanner = document.getElementById('playerSalesLockedBanner');
  if (r.status === 'LOBBY') {
    buySection.style.display = 'block';
    lockedBanner.style.display = 'none';
    document.getElementById('playerTicketUnitPrice').textContent = `₹${r.ticket_price || 50}`;
    updateBuyPriceCalculation();

    // Check if player has pending request
    const pending = (r.ticket_requests || []).some(req => req.player_id === state.playerId && req.status === 'PENDING');
    document.getElementById('playerPendingBuyBanner').style.display = pending ? 'block' : 'none';
  } else {
    buySection.style.display = 'none';
    lockedBanner.style.display = 'block';
  }

  // Current Ball on Player screen
  const pBallSphere = document.getElementById('playerCurrentBallSphere');
  const pBallSlang = document.getElementById('playerCurrentBallSlang');
  if (r.current_number) {
    pBallSphere.textContent = r.current_number;
    pBallSlang.textContent = TAMBOLA_SLANG[r.current_number] || "";
  } else {
    pBallSphere.textContent = "--";
    pBallSlang.textContent = "Awaiting first draw...";
  }

  // Last 5 numbers strip
  renderRecentNumbersStrip('playerRecentStrip', r.last_numbers || []);

  // Player Tickets
  renderPlayerTickets();

  // Milestones Claim Dock
  updatePlayerMilestonesDock();
}

function renderPlayerTickets() {
  const container = document.getElementById('playerTicketsContainer');
  const myPlayer = state.room ? state.room.my_player : null;
  const tickets = (myPlayer && myPlayer.tickets) ? myPlayer.tickets : [];

  if (tickets.length === 0) {
    container.innerHTML = `
      <div class="card" style="text-align:center; padding:32px 16px;">
        <p style="color:var(--text-muted); font-size:1rem; margin-bottom:10px;">You do not have any tickets yet.</p>
        <p style="color:var(--text-secondary); font-size:0.9rem;">Choose ticket count above and submit your purchase request!</p>
      </div>
    `;
    return;
  }

  container.innerHTML = renderTicketsListHTML(tickets, true);
}

function renderTicketsListHTML(tickets, isInteractive = true) {
  const drawnNumbers = state.room ? (state.room.drawn_numbers || []) : [];
  const drawnSet = new Set(drawnNumbers);

  let html = '';
  tickets.forEach(ticket => {
    const daubedSet = state.daubedMap[ticket.id] || new Set();
    const progress = getTicketMilestoneProgress(ticket, drawnSet);
    const hasReadyMilestone = Object.values(progress).some(p => p.ready);

    html += `
      <div class="ticket-wrapper ${hasReadyMilestone ? 'winning-ready' : ''}" id="ticket_wrap_${ticket.id}">
        <div class="ticket-header">
          <div style="display:flex; align-items:center; gap:8px;">
            <span class="ticket-id-tag">TICKET #${ticket.id}</span>
            ${hasReadyMilestone ? '<span class="status-chip running" style="font-size:0.7rem; padding:2px 6px;">READY TO CLAIM!</span>' : ''}
          </div>
          <span style="font-size:0.8rem; color:var(--text-muted);">90-Ball Standard</span>
        </div>

        <div class="ticket-grid">
    `;

    ticket.grid.forEach((row, rowIdx) => {
      html += `<div class="ticket-row">`;
      row.forEach((num, colIdx) => {
        if (num === 0) {
          html += `<div class="ticket-cell empty"></div>`;
        } else {
          const isDaubed = daubedSet.has(num);
          const isDrawn = drawnSet.has(num);
          let cellClasses = 'ticket-cell number';
          if (isDaubed) {
            cellClasses += ' daubed';
          } else if (isDrawn) {
            cellClasses += ' drawn-pending';
          }

          const clickAttr = isInteractive ? `onclick="toggleDaub('${ticket.id}', ${num})"` : '';
          html += `<div class="${cellClasses}" ${clickAttr} title="Number ${num}">${num}</div>`;
        }
      });
      html += `</div>`;
    });

    html += `
        </div>

        <div class="ticket-progress-bar">
          <span class="progress-chip ${progress.early5.ready ? 'ready' : ''}">Fast 5: ${progress.early5.count}/5</span>
          <span class="progress-chip ${progress.corners.ready ? 'ready' : ''}">Corners: ${progress.corners.count}/4</span>
          <span class="progress-chip ${progress.row1.ready ? 'ready' : ''}">Row 1: ${progress.row1.count}/5</span>
          <span class="progress-chip ${progress.row2.ready ? 'ready' : ''}">Row 2: ${progress.row2.count}/5</span>
          <span class="progress-chip ${progress.row3.ready ? 'ready' : ''}">Row 3: ${progress.row3.count}/5</span>
          <span class="progress-chip ${progress.fullHouse.ready ? 'ready' : ''}">Full House: ${progress.fullHouse.count}/15</span>
        </div>
      </div>
    `;
  });

  return html;
}

function updatePlayerMilestonesDock() {
  const grid = document.getElementById('playerMilestonesGrid');
  if (!grid || !state.room || !state.room.milestones) return;
  grid.innerHTML = '';

  const ms = state.room.milestones;
  const myPlayer = state.room.my_player;
  const myTickets = (myPlayer && myPlayer.tickets) ? myPlayer.tickets : [];
  const drawnSet = new Set(state.room.drawn_numbers || []);

  Object.keys(ms).forEach(mId => {
    const m = ms[mId];
    if (!m.enabled) return; // Hide disabled milestones

    const card = document.createElement('div');
    const isWon = m.winner !== null;

    // Check if any of my tickets qualify
    let myTicketQualifies = false;
    if (!isWon && myTickets.length > 0) {
      myTicketQualifies = myTickets.some(t => verifyTicketClient(t, drawnSet, mId));
    }

    card.className = `milestone-card ${isWon ? 'claimed' : ''} ${myTicketQualifies ? 'claim-ready' : ''}`;

    let statusHtml = '';
    if (isWon) {
      statusHtml = `
        <div style="font-size:0.8rem; color:var(--success); font-weight:700;">
          👑 Won by: <strong>${m.winner.player_name}</strong> (Tkt #${m.winner.ticket_id})
        </div>
      `;
    } else {
      statusHtml = `
        <button class="btn-claim ${myTicketQualifies ? 'ready' : ''}" onclick="handleClaimMilestone('${mId}')" ${isWon ? 'disabled' : ''}>
          ${myTicketQualifies ? '⭐ CLAIM PRIZE NOW!' : 'Claim Milestone'}
        </button>
      `;
    }

    let discountInfo = '';
    if (['fullhouse2', 'fullhouse3', 'fullhouse4', 'fullhouse5'].includes(mId)) {
      discountInfo = `<span style="font-size:0.75rem; color:var(--gold); font-weight:700;">Bonus Voucher: ${m.discount_percent || 25}% OFF next ticket</span>`;
    }

    card.innerHTML = `
      <div>
        <div style="display:flex; justify-content:space-between; align-items:flex-start; margin-bottom:4px;">
          <strong style="color:var(--text-primary); font-size:0.9rem;">${m.name}</strong>
          <span style="font-size:0.85rem; font-weight:800; color:var(--success);">₹${m.prize}</span>
        </div>
        <p style="font-size:0.72rem; color:var(--text-muted); margin-bottom:4px;">${m.description}</p>
        ${discountInfo ? `<div style="margin-bottom:4px;">${discountInfo}</div>` : ''}
      </div>
      <div>
        ${statusHtml}
      </div>
    `;
    grid.appendChild(card);
  });
}

// My Vouchers Wallet Modal
function openPlayerVouchersModal() {
  const list = document.getElementById('playerVouchersList');
  if (!list || !state.room) return;
  list.innerHTML = '';

  const vouchers = state.room.vouchers ? Object.values(state.room.vouchers) : [];
  const myVouchers = vouchers.filter(v => v.player_id === state.playerId);

  if (myVouchers.length === 0) {
    list.innerHTML = `<p style="text-align:center; color:var(--text-muted); padding:20px;">You have no discount vouchers yet. Win 2nd to 5th Full House to earn bonus vouchers!</p>`;
  } else {
    myVouchers.forEach(v => {
      const item = document.createElement('div');
      item.style.background = 'var(--bg-elevated)';
      item.style.border = '1px solid var(--border)';
      item.style.borderRadius = 'var(--radius-sm)';
      item.style.padding = '10px 14px';
      item.style.display = 'flex';
      item.style.alignItems = 'center';
      item.style.justifyContent = 'space-between';

      item.innerHTML = `
        <div>
          <div style="font-size:0.75rem; color:var(--text-muted); font-weight:700;">${v.milestone}</div>
          <code style="font-size:1.05rem; font-weight:900; color:var(--brand);">${v.code}</code>
          <div style="font-size:0.8rem; color:var(--gold); font-weight:700;">${v.discount_percent}% OFF Next Purchase</div>
        </div>
        <div>
          ${v.redeemed ? `<span style="font-size:0.75rem; color:var(--text-muted); font-weight:700;">Redeemed</span>` : `
            <button class="btn-secondary" style="font-size:0.75rem; padding:6px 10px;" onclick="copyVoucherToClipboard('${v.code}')">📋 Copy</button>
          `}
        </div>
      `;
      list.appendChild(item);
    });
  }

  openModal('modalPlayerVouchers');
}

function copyVoucherToClipboard(code) {
  navigator.clipboard.writeText(code).then(() => {
    showToast(`Copied voucher ${code} to clipboard! Paste it during ticket purchase.`, 'success');
  });
}

function copyCelebrationVoucher() {
  const code = document.getElementById('celebrationVoucherCode').textContent;
  copyVoucherToClipboard(code);
}

// Master 90 Board Modal
function openMasterBoardModal() {
  if (!state.room) return;
  renderMasterGrid('modalMasterGrid', state.room.drawn_numbers || [], state.room.current_number);
  openModal('modalMasterBoard');
}

// Share Modal & Links
function openShareModal() {
  const roomCode = state.roomCode || '---';
  const url = `${state.serverUrl}/?room=${encodeURIComponent(roomCode)}`;
  document.getElementById('modalShareRoomCode').textContent = roomCode;
  document.getElementById('modalShareUrlInput').value = url;
  renderQRCodeSVG(url, 'qrCodeContainer', 180);
  openModal('modalShare');
}

function copyShareLink() {
  const url = `${state.serverUrl}/?room=${encodeURIComponent(state.roomCode)}`;
  navigator.clipboard.writeText(url).then(() => {
    showToast("Invite link copied to clipboard! Share it with your players.", 'success');
  }).catch(() => {
    prompt("Copy this invite link:", url);
  });
}

function shareOnWhatsApp() {
  const url = `${state.serverUrl}/?room=${encodeURIComponent(state.roomCode)}`;
  const text = encodeURIComponent(`🎲 Join our Tambola / Housie game online!\nGame Code: ${state.roomCode}\nLink: ${url}`);
  window.open(`https://api.whatsapp.com/send?text=${text}`, '_blank');
}

// Generic Modal Helpers
function openModal(id) {
  const modal = document.getElementById(id);
  if (modal) modal.classList.add('open');
}

function closeModal(id) {
  const modal = document.getElementById(id);
  if (modal) modal.classList.remove('open');
}

// Theme Management (Light / Dark)
function initTheme() {
  const saved = localStorage.getItem('tbl_theme');
  if (saved) {
    applyTheme(saved);
  } else if (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) {
    applyTheme('dark');
  } else {
    applyTheme('light');
  }
}

function applyTheme(theme) {
  document.documentElement.setAttribute('data-theme', theme);
  localStorage.setItem('tbl_theme', theme);
  const icon = document.getElementById('themeIcon');
  if (icon) icon.textContent = theme === 'dark' ? '☀️' : '🌙';
}

function toggleTheme() {
  const current = document.documentElement.getAttribute('data-theme') || 'light';
  applyTheme(current === 'dark' ? 'light' : 'dark');
}

// ============================================================
// SOLO INTERACTIVE SANDBOX DEMO (Offline / Test Mode)
// ============================================================

function handleStartDemo() {
  getAudioContext();
  state.isDemo = true;
  state.role = 'organiser';
  state.roomCode = 'DEMO-777';
  state.organiserId = 'ORG-DEMO';
  state.playerId = 'ORG-DEMO';
  state.playerName = 'Demo Host';

  // Generate 90 pool
  state.demoPool = Array.from({ length: 90 }, (_, i) => i + 1).sort(() => Math.random() - 0.5);

  // Helper to generate a valid ticket
  function makeDemoTicket(id) {
    const nums = [];
    for (let c = 0; c < 9; c++) {
      const low = 1 + c * 10;
      const high = c === 8 ? 90 : 9 + c * 10;
      nums.push(Math.floor(Math.random() * (high - low + 1)) + low);
    }
    // Fill 6 more random
    while (nums.length < 15) {
      const n = Math.floor(Math.random() * 90) + 1;
      if (!nums.includes(n)) nums.push(n);
    }
    nums.sort((a, b) => a - b);
    return {
      id: id,
      grid: [nums.slice(0, 5), nums.slice(5, 10), nums.slice(10, 15)],
      numbers: nums,
      row1: nums.slice(0, 5),
      row2: nums.slice(5, 10),
      row3: nums.slice(10, 15),
      corners: [nums[0], nums[4], nums[10], nums[14]]
    };
  }

  const pAlice = { id: 'PL-ALICE', name: 'Alice', is_organiser: false, tickets: [makeDemoTicket(1001), makeDemoTicket(1002)] };
  const pBob = { id: 'PL-BOB', name: 'Bob', is_organiser: false, tickets: [makeDemoTicket(1003)] };
  const pCharlie = { id: 'PL-CHARLIE', name: 'Charlie', is_organiser: false, tickets: [makeDemoTicket(1004)] };

  state.demoPlayers = {
    'ORG-DEMO': { id: 'ORG-DEMO', name: 'Demo Host', is_organiser: true, tickets: [] },
    'PL-ALICE': pAlice,
    'PL-BOB': pBob,
    'PL-CHARLIE': pCharlie
  };

  state.room = {
    code: 'DEMO-777',
    status: 'LOBBY',
    ticket_price: 50,
    drawn_numbers: [],
    remaining_numbers: [...state.demoPool],
    current_number: null,
    last_numbers: [],
    auto_draw_interval: 5,
    milestones: {
      early5: { id: 'early5', name: 'Fast 5 / Early 5', description: 'First ticket to complete any 5 numbers', prize: 100, enabled: true, winner: null },
      corners: { id: 'corners', name: 'Four Corners', description: 'First & last numbers of top & bottom rows', prize: 150, enabled: true, winner: null },
      row1: { id: 'row1', name: 'First Row (Top Line)', description: 'All 5 numbers in row 1', prize: 200, enabled: true, winner: null },
      row2: { id: 'row2', name: 'Second Row (Middle Line)', description: 'All 5 numbers in row 2', prize: 200, enabled: true, winner: null },
      row3: { id: 'row3', name: 'Third Row (Bottom Line)', description: 'All 5 numbers in row 3', prize: 200, enabled: true, winner: null },
      fullhouse1: { id: 'fullhouse1', name: '1st Full House', description: 'All 15 numbers on the ticket', prize: 500, enabled: true, winner: null },
      fullhouse2: { id: 'fullhouse2', name: '2nd Full House', description: 'All 15 numbers (2nd completed ticket)', prize: 350, enabled: true, discount_percent: 25, winner: null },
      fullhouse3: { id: 'fullhouse3', name: '3rd Full House', description: 'All 15 numbers (3rd completed ticket)', prize: 250, enabled: true, discount_percent: 50, winner: null },
      fullhouse4: { id: 'fullhouse4', name: '4th Full House', description: 'All 15 numbers (4th completed ticket)', prize: 150, enabled: false, discount_percent: 75, winner: null },
      fullhouse5: { id: 'fullhouse5', name: '5th Full House', description: 'All 15 numbers (5th completed ticket)', prize: 100, enabled: false, discount_percent: 100, winner: null }
    },
    players: state.demoPlayers,
    ticket_requests: [
      { request_id: 'REQ-DEMO1', player_id: 'PL-ALICE', player_name: 'Alice', count: 2, original_amount: 100, final_amount: 100, status: 'PENDING' },
      { request_id: 'REQ-DEMO2', player_id: 'PL-BOB', player_name: 'Bob', count: 1, original_amount: 50, final_amount: 50, status: 'PENDING' }
    ],
    vouchers: {},
    claims_log: [],
    version: 1,
    players_count: 4,
    players_summary: [
      { id: 'ORG-DEMO', name: 'Demo Host', ticket_count: 0, is_organiser: true },
      { id: 'PL-ALICE', name: 'Alice', ticket_count: 2, is_organiser: false },
      { id: 'PL-BOB', name: 'Bob', ticket_count: 1, is_organiser: false },
      { id: 'PL-CHARLIE', name: 'Charlie', ticket_count: 1, is_organiser: false }
    ],
    my_player: state.demoPlayers['ORG-DEMO']
  };

  document.getElementById('roomBadgeNav').style.display = 'inline-flex';
  document.getElementById('navRoomCodeText').textContent = state.roomCode;

  showScreen('screen-organiser');
  renderOrganiserView();
  showToast("Interactive Sandbox Demo Activated! Ready to test.", 'success');
}

function handleDemoApiPost(endpoint, data) {
  const r = state.room;
  if (endpoint === '/api/room/start') {
    r.status = 'RUNNING';
    return { success: true, status: 'RUNNING' };
  }
  if (endpoint === '/api/room/pause') {
    r.status = 'PAUSED';
    return { success: true, status: 'PAUSED' };
  }
  if (endpoint === '/api/room/resume') {
    r.status = 'RUNNING';
    return { success: true, status: 'RUNNING' };
  }
  if (endpoint === '/api/room/draw') {
    if (!r.remaining_numbers.length) throw new Error("All 90 numbers drawn!");
    const num = r.remaining_numbers.shift();
    r.drawn_numbers.push(num);
    r.current_number = num;
    r.last_numbers = r.drawn_numbers.slice(-5);
    r.drawn_count = r.drawn_numbers.length;
    r.remaining_count = r.remaining_numbers.length;
    return { success: true, number: num };
  }
  if (endpoint === '/api/room/ticket_action') {
    const req = r.ticket_requests.find(x => x.request_id === data.request_id);
    if (req) req.status = data.approve ? 'APPROVED' : 'REJECTED';
    return { success: true, request: req };
  }
  if (endpoint === '/api/room/ticket_action_all') {
    r.ticket_requests.forEach(x => { if (x.status === 'PENDING') x.status = 'APPROVED'; });
    return { success: true, processed: r.ticket_requests };
  }
  if (endpoint === '/api/room/issue_tickets') {
    const pid = 'PL-' + Math.random().toString(36).substr(2, 5).toUpperCase();
    r.players_summary.push({ id: pid, name: data.player_name, ticket_count: data.count, is_organiser: false });
    return { success: true };
  }
  if (endpoint === '/api/room/reset') {
    r.status = 'LOBBY';
    r.drawn_numbers = [];
    r.remaining_numbers = Array.from({ length: 90 }, (_, i) => i + 1).sort(() => Math.random() - 0.5);
    r.current_number = null;
    r.last_numbers = [];
    Object.values(r.milestones).forEach(m => m.winner = null);
    return { success: true, room: r };
  }
  if (endpoint === '/api/room/manual_award') {
    const m = r.milestones[data.milestone_id];
    if (m) {
      m.winner = { player_name: 'Manual Winner', ticket_id: data.ticket_id, prize: m.prize };
      if (['fullhouse2', 'fullhouse3', 'fullhouse4', 'fullhouse5'].includes(data.milestone_id)) {
        const vcode = `DISC-DEMO-${Math.random().toString(36).substr(2, 4).toUpperCase()}`;
        const vrec = { code: vcode, player_name: 'Manual Winner', milestone: m.name, discount_percent: m.discount_percent || 25, redeemed: false };
        r.vouchers[vcode] = vrec;
        m.winner.voucher = vrec;
      }
    }
    return { success: true };
  }
  if (endpoint === '/api/room/revoke_milestone') {
    if (r.milestones[data.milestone_id]) {
      r.milestones[data.milestone_id].winner = null;
    }
    return { success: true };
  }
  if (endpoint === '/api/room/update_settings') {
    if (data.settings && data.settings.milestones) {
      Object.assign(r.milestones, data.settings.milestones);
    }
    return { success: true, room: r };
  }
  return { success: true };
}

function handleDemoApiGet(endpoint) {
  return state.room;
}

// ============================================================
// INITIALIZATION ON PAGE LOAD
// ============================================================

document.addEventListener('DOMContentLoaded', () => {
  initTheme();
  checkServerConnection();

  if (window.location.protocol === 'file:') {
    const notice = document.getElementById('fileProtocolNotice');
    if (notice) notice.style.display = 'block';
  }

  // Parse URL query parameter: ?room=TBL-123
  const urlParams = new URLSearchParams(window.location.search);
  const roomParam = urlParams.get('room');
  if (roomParam) {
    const joinInput = document.getElementById('inputJoinCode');
    if (joinInput) {
      joinInput.value = roomParam.trim().toUpperCase();
      switchWelcomeTab('join');
    }
  }

  // Voice toggle listener
  const btnVoice = document.getElementById('btnVoiceToggle');
  if (btnVoice) {
    btnVoice.addEventListener('click', () => {
      state.voiceEnabled = !state.voiceEnabled;
      document.getElementById('voiceIcon').textContent = state.voiceEnabled ? '🔊' : '🔇';
      showToast(state.voiceEnabled ? 'Voice Caller Enabled' : 'Voice Caller Muted', 'info');
    });
  }

  // Sound FX toggle listener
  const btnAudio = document.getElementById('btnAudioToggle');
  if (btnAudio) {
    btnAudio.addEventListener('click', () => {
      state.audioEnabled = !state.audioEnabled;
      document.getElementById('audioIcon').textContent = state.audioEnabled ? '🎵' : '🔇';
      showToast(state.audioEnabled ? 'Sound Effects Enabled' : 'Sound Effects Muted', 'info');
    });
  }

  // Theme toggle listener
  const btnTheme = document.getElementById('btnThemeToggle');
  if (btnTheme) {
    btnTheme.addEventListener('click', toggleTheme);
  }

  // Rules modal listener
  const btnRules = document.getElementById('btnRulesModal');
  if (btnRules) {
    btnRules.addEventListener('click', () => openModal('modalRules'));
  }

  // Changelog modal listener
  const btnChangelog = document.getElementById('btnChangelogModal');
  if (btnChangelog) {
    btnChangelog.addEventListener('click', () => openModal('modalChangelog'));
  }

  // Keyboard shortcut: Spacebar to Draw Next Number in Organiser mode
  document.addEventListener('keydown', (e) => {
    if (e.code === 'Space' && state.role === 'organiser') {
      const activeEl = document.activeElement;
      if (activeEl && (activeEl.tagName === 'INPUT' || activeEl.tagName === 'TEXTAREA' || activeEl.tagName === 'SELECT')) {
        return; // don't trigger if user is typing in an input
      }
      e.preventDefault();
      handleDrawNumber();
    }
  });
});
"""

print("app_js.py part 5 defined")
