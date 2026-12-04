#!/usr/bin/env python3
"""
Tambola / Housie Online Game Server
Version: 1.0.0
Author: Built for Jayadeep / Enchanté
Zero external dependencies - standard Python 3 only (http.server, socketserver, json, threading)
"""

import http.server
import socketserver
import json
import random
import string
import time
import socket
import subprocess
import os
import sys
import threading
import urllib.parse
from datetime import datetime

PORT = 8888
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tambola_state.json")

# -------------------------------------------------------------
# Ticket Generation Engine
# Strictly complies with 90-ball Tambola rules:
# - 3 rows x 9 columns
# - Exactly 15 numbers (5 per row)
# - Column c covers range [1+10*c, 9+10*c] (col 0: 1-9, col 8: 80-90)
# - Each column has 1, 2, or 3 numbers (at least 1, at most 3)
# - Numbers in each column are sorted ascending top-to-bottom
# - No duplicate numbers
# -------------------------------------------------------------
def generate_tambola_ticket(ticket_id):
    ranges = [
        (1, 9), (10, 19), (20, 29), (30, 39), (40, 49),
        (50, 59), (60, 69), (70, 79), (80, 90)
    ]
    for _ in range(500):
        col_counts = [1] * 9
        for c in random.sample(range(9), 6):
            col_counts[c] += 1

        row_counts = [0, 0, 0]
        col_rows = {}
        success = True
        cols_sorted = sorted(range(9), key=lambda c: col_counts[c], reverse=True)
        for c in cols_sorted:
            count = col_counts[c]
            avail = [0, 1, 2]
            random.shuffle(avail)
            avail.sort(key=lambda r: row_counts[r])
            chosen = avail[:count]
            if any(row_counts[r] + 1 > 5 for r in chosen):
                success = False
                break
            for r in chosen:
                row_counts[r] += 1
            col_rows[c] = chosen

        if success and row_counts == [5, 5, 5]:
            grid = [[0] * 9 for _ in range(3)]
            for c in range(9):
                low, high = ranges[c]
                nums = sorted(random.sample(range(low, high + 1), col_counts[c]))
                rows = sorted(col_rows[c])
                for r, num in zip(rows, nums):
                    grid[r][c] = num
            
            flat_numbers = [x for row in grid for x in row if x > 0]
            # Calculate corners
            r0 = [x for x in grid[0] if x > 0]
            r2 = [x for x in grid[2] if x > 0]
            corners = [r0[0], r0[-1], r2[0], r2[-1]]

            return {
                "id": ticket_id,
                "grid": grid,
                "numbers": flat_numbers,
                "row1": r0,
                "row2": [x for x in grid[1] if x > 0],
                "row3": r2,
                "corners": corners
            }
    raise RuntimeError("Failed to generate ticket")


# -------------------------------------------------------------
# Local Network IP Discovery
# -------------------------------------------------------------
def get_lan_ips():
    ips = []
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.settimeout(0.5)
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
        s.close()
        if ip and not ip.startswith('127.'):
            ips.append(ip)
    except Exception:
        pass

    try:
        out = subprocess.check_output(['ifconfig'], universal_newlines=True)
        for line in out.splitlines():
            line = line.strip()
            if line.startswith('inet ') and not line.startswith('inet 127.'):
                parts = line.split()
                ip = parts[1]
                if ip not in ips:
                    ips.append(ip)
    except Exception:
        pass
    if not ips:
        ips.append("127.0.0.1")
    return ips


# -------------------------------------------------------------
# Game Manager & State Store
# -------------------------------------------------------------
class GameManager:
    def __init__(self):
        self.lock = threading.RLock()
        self.rooms = {}
        self.ticket_counter = 1000
        self.load_state()

    def save_state(self):
        with self.lock:
            try:
                clean_data = {}
                for code, room in self.rooms.items():
                    # deep copy serializable parts
                    clean_data[code] = {
                        "code": room["code"],
                        "created_at": room["created_at"],
                        "status": room["status"],
                        "ticket_price": room["ticket_price"],
                        "drawn_numbers": room["drawn_numbers"],
                        "remaining_numbers": room["remaining_numbers"],
                        "current_number": room["current_number"],
                        "last_numbers": room["last_numbers"],
                        "auto_draw_interval": room["auto_draw_interval"],
                        "milestones": room["milestones"],
                        "players": room["players"],
                        "ticket_requests": room["ticket_requests"],
                        "vouchers": room["vouchers"],
                        "claims_log": room["claims_log"],
                        "version": room["version"]
                    }
                with open(DATA_FILE, "w", encoding="utf-8") as f:
                    json.dump({"rooms": clean_data, "ticket_counter": self.ticket_counter}, f, indent=2)
            except Exception as e:
                print(f"[Warning] Failed to persist state: {e}", file=sys.stderr)

    def load_state(self):
        if not os.path.exists(DATA_FILE):
            return
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.rooms = data.get("rooms", {})
                self.ticket_counter = data.get("ticket_counter", 1000)
                print(f"[GameManager] Loaded {len(self.rooms)} room(s) from {DATA_FILE}")
        except Exception as e:
            print(f"[Warning] Failed to read state: {e}", file=sys.stderr)

    def create_room(self, organiser_name="Organiser", custom_code=None, ticket_price=50):
        with self.lock:
            if custom_code:
                code = custom_code.strip().upper()
            else:
                code = "TBL-" + "".join(random.choices(string.digits, k=3))
                while code in self.rooms:
                    code = "TBL-" + "".join(random.choices(string.digits, k=3))

            pool = list(range(1, 91))
            random.shuffle(pool)

            room = {
                "code": code,
                "created_at": datetime.now().isoformat(),
                "status": "LOBBY",  # LOBBY, RUNNING, PAUSED, ENDED
                "ticket_price": float(ticket_price),
                "drawn_numbers": [],
                "remaining_numbers": pool,
                "current_number": None,
                "last_numbers": [],
                "auto_draw_interval": 5,
                "milestones": {
                    "early5": {
                        "id": "early5",
                        "name": "Fast 5 / Early 5",
                        "description": "First ticket to complete any 5 numbers",
                        "prize": 100,
                        "enabled": True,
                        "winner": None
                    },
                    "corners": {
                        "id": "corners",
                        "name": "Four Corners",
                        "description": "First & last numbers of top & bottom rows",
                        "prize": 150,
                        "enabled": True,
                        "winner": None
                    },
                    "row1": {
                        "id": "row1",
                        "name": "First Row (Top Line)",
                        "description": "All 5 numbers in row 1",
                        "prize": 200,
                        "enabled": True,
                        "winner": None
                    },
                    "row2": {
                        "id": "row2",
                        "name": "Second Row (Middle Line)",
                        "description": "All 5 numbers in row 2",
                        "prize": 200,
                        "enabled": True,
                        "winner": None
                    },
                    "row3": {
                        "id": "row3",
                        "name": "Third Row (Bottom Line)",
                        "description": "All 5 numbers in row 3",
                        "prize": 200,
                        "enabled": True,
                        "winner": None
                    },
                    "fullhouse1": {
                        "id": "fullhouse1",
                        "name": "1st Full House",
                        "description": "All 15 numbers on the ticket",
                        "prize": 500,
                        "enabled": True,
                        "winner": None
                    },
                    "fullhouse2": {
                        "id": "fullhouse2",
                        "name": "2nd Full House",
                        "description": "All 15 numbers (2nd completed ticket)",
                        "prize": 350,
                        "enabled": True,
                        "discount_percent": 25,
                        "winner": None
                    },
                    "fullhouse3": {
                        "id": "fullhouse3",
                        "name": "3rd Full House",
                        "description": "All 15 numbers (3rd completed ticket)",
                        "prize": 250,
                        "enabled": True,
                        "discount_percent": 50,
                        "winner": None
                    },
                    "fullhouse4": {
                        "id": "fullhouse4",
                        "name": "4th Full House",
                        "description": "All 15 numbers (4th completed ticket)",
                        "prize": 150,
                        "enabled": False,
                        "discount_percent": 75,
                        "winner": None
                    },
                    "fullhouse5": {
                        "id": "fullhouse5",
                        "name": "5th Full House",
                        "description": "All 15 numbers (5th completed ticket)",
                        "prize": 100,
                        "enabled": False,
                        "discount_percent": 100,
                        "winner": None
                    }
                },
                "players": {},
                "ticket_requests": [],
                "vouchers": {},
                "claims_log": [],
                "version": 1
            }

            # Register organiser as player
            org_id = "ORG-" + "".join(random.choices(string.ascii_uppercase + string.digits, k=6))
            room["players"][org_id] = {
                "id": org_id,
                "name": organiser_name,
                "is_organiser": True,
                "tickets": [],
                "joined_at": datetime.now().isoformat()
            }
            room["organiser_id"] = org_id

            self.rooms[code] = room
            self.save_state()
            return room, org_id

    def get_room(self, code):
        with self.lock:
            return self.rooms.get(code.strip().upper())

    def join_player(self, code, name):
        with self.lock:
            room = self.get_room(code)
            if not room:
                return None, "Game room not found"

            # Check if player already exists by name
            for pid, p in room["players"].items():
                if p["name"].strip().lower() == name.strip().lower():
                    return p, None

            pid = "PL-" + "".join(random.choices(string.ascii_uppercase + string.digits, k=6))
            player = {
                "id": pid,
                "name": name.strip(),
                "is_organiser": False,
                "tickets": [],
                "joined_at": datetime.now().isoformat()
            }
            room["players"][pid] = player
            room["version"] += 1
            self.save_state()
            return player, None

    def request_tickets(self, code, player_id, count, voucher_code=None):
        with self.lock:
            room = self.get_room(code)
            if not room:
                return None, "Game room not found"

            if room["status"] != "LOBBY":
                return None, "Ticket sales closed! The game is already in progress."

            if player_id not in room["players"]:
                return None, "Player not registered in this room"

            count = max(1, min(6, int(count)))
            price_per_ticket = room["ticket_price"]
            orig_amount = count * price_per_ticket
            discount_pct = 0
            valid_voucher = None

            if voucher_code:
                vcode = voucher_code.strip().upper()
                v = room["vouchers"].get(vcode)
                if v and not v.get("redeemed"):
                    discount_pct = v.get("discount_percent", 0)
                    valid_voucher = vcode
                else:
                    return None, "Invalid or already redeemed voucher code"

            final_amount = orig_amount * (1.0 - (discount_pct / 100.0))

            req_id = "REQ-" + "".join(random.choices(string.ascii_uppercase + string.digits, k=6))
            req = {
                "request_id": req_id,
                "player_id": player_id,
                "player_name": room["players"][player_id]["name"],
                "count": count,
                "voucher_code": valid_voucher,
                "discount_percent": discount_pct,
                "original_amount": orig_amount,
                "final_amount": round(final_amount, 2),
                "status": "PENDING",
                "created_at": datetime.now().isoformat()
            }
            room["ticket_requests"].append(req)
            room["version"] += 1
            self.save_state()
            return req, None

    def action_ticket_request(self, code, request_id, approve=True):
        with self.lock:
            room = self.get_room(code)
            if not room:
                return None, "Game room not found"

            req = next((r for r in room["ticket_requests"] if r["request_id"] == request_id), None)
            if not req:
                return None, "Ticket request not found"

            if req["status"] != "PENDING":
                return None, f"Request already {req['status'].lower()}"

            if not approve:
                req["status"] = "REJECTED"
                room["version"] += 1
                self.save_state()
                return req, None

            # Approve: generate tickets
            player_id = req["player_id"]
            if player_id not in room["players"]:
                return None, "Player no longer in room"

            generated = []
            for _ in range(req["count"]):
                self.ticket_counter += 1
                t = generate_tambola_ticket(self.ticket_counter)
                room["players"][player_id]["tickets"].append(t)
                generated.append(t["id"])

            if req.get("voucher_code") and req["voucher_code"] in room["vouchers"]:
                room["vouchers"][req["voucher_code"]]["redeemed"] = True
                room["vouchers"][req["voucher_code"]]["redeemed_by"] = player_id

            req["status"] = "APPROVED"
            req["issued_ticket_ids"] = generated
            room["version"] += 1
            self.save_state()
            return req, None

    def action_all_ticket_requests(self, code, approve=True):
        with self.lock:
            room = self.get_room(code)
            if not room:
                return None, "Game room not found"

            pending = [r for r in room["ticket_requests"] if r["status"] == "PENDING"]
            if not pending:
                return [], None

            processed = []
            for req in pending:
                res, err = self.action_ticket_request(code, req["request_id"], approve=approve)
                if res:
                    processed.append(res)
            return processed, None

    def issue_direct_tickets(self, code, player_name, count):
        with self.lock:
            room = self.get_room(code)
            if not room:
                return None, "Game room not found"

            # Check if player exists by name
            player = None
            for p in room["players"].values():
                if p["name"].strip().lower() == player_name.strip().lower():
                    player = p
                    break

            if not player:
                pid = "PL-" + "".join(random.choices(string.ascii_uppercase + string.digits, k=6))
                player = {
                    "id": pid,
                    "name": player_name.strip(),
                    "is_organiser": False,
                    "tickets": [],
                    "joined_at": datetime.now().isoformat()
                }
                room["players"][pid] = player

            count = max(1, min(6, int(count)))
            generated = []
            for _ in range(count):
                self.ticket_counter += 1
                t = generate_tambola_ticket(self.ticket_counter)
                player["tickets"].append(t)
                generated.append(t["id"])

            req_id = "DIR-" + "".join(random.choices(string.ascii_uppercase + string.digits, k=6))
            audit_req = {
                "request_id": req_id,
                "player_id": player["id"],
                "player_name": player["name"],
                "count": count,
                "voucher_code": None,
                "discount_percent": 0,
                "original_amount": count * room["ticket_price"],
                "final_amount": count * room["ticket_price"],
                "status": "APPROVED",
                "issued_ticket_ids": generated,
                "created_at": datetime.now().isoformat()
            }
            room["ticket_requests"].append(audit_req)
            room["version"] += 1
            self.save_state()
            return {"player": player, "tickets": generated}, None

    def start_game(self, code):
        with self.lock:
            room = self.get_room(code)
            if not room:
                return None, "Game room not found"
            
            # Count total approved tickets
            total_tickets = sum(len(p["tickets"]) for p in room["players"].values())
            if total_tickets == 0:
                return None, "Cannot start game: No tickets have been approved yet!"

            room["status"] = "RUNNING"
            room["version"] += 1
            self.save_state()
            return room, None

    def pause_game(self, code):
        with self.lock:
            room = self.get_room(code)
            if not room:
                return None, "Game room not found"
            room["status"] = "PAUSED"
            room["version"] += 1
            self.save_state()
            return room, None

    def resume_game(self, code):
        with self.lock:
            room = self.get_room(code)
            if not room:
                return None, "Game room not found"
            room["status"] = "RUNNING"
            room["version"] += 1
            self.save_state()
            return room, None

    def draw_number(self, code):
        with self.lock:
            room = self.get_room(code)
            if not room:
                return None, "Game room not found"

            if room["status"] not in ("RUNNING", "LOBBY"):
                return None, f"Game is currently {room['status']}"

            if not room["remaining_numbers"]:
                room["status"] = "ENDED"
                room["version"] += 1
                self.save_state()
                return None, "All 90 numbers have been drawn! Game Completed."

            num = room["remaining_numbers"].pop(0)
            room["drawn_numbers"].append(num)
            room["current_number"] = num
            room["last_numbers"] = room["drawn_numbers"][-5:]
            if room["status"] == "LOBBY":
                room["status"] = "RUNNING"

            room["version"] += 1
            self.save_state()
            return num, None

    def claim_milestone(self, code, player_id, ticket_id, milestone_id):
        with self.lock:
            room = self.get_room(code)
            if not room:
                return None, "Game room not found"

            milestone = room["milestones"].get(milestone_id)
            if not milestone:
                return None, "Milestone does not exist"

            if not milestone["enabled"]:
                return None, f"Milestone '{milestone['name']}' is not enabled for this game"

            if milestone["winner"] is not None:
                return None, f"Milestone '{milestone['name']}' has already been claimed by {milestone['winner']['player_name']}"

            player = room["players"].get(player_id)
            if not player:
                return None, "Player not found"

            ticket = next((t for t in player["tickets"] if str(t["id"]) == str(ticket_id)), None)
            if not ticket:
                return None, "Ticket does not belong to this player"

            # Prevent a ticket that already won Full House 1 from winning FH2..5
            if milestone_id.startswith("fullhouse"):
                for m_id, m in room["milestones"].items():
                    if m_id.startswith("fullhouse") and m["winner"] and str(m["winner"].get("ticket_id")) == str(ticket_id):
                        return None, f"This ticket (# {ticket_id}) has already won {m['name']}!"

            # Sequence check for Full Houses (must be won in order 1 -> 2 -> 3 -> 4 -> 5)
            if milestone_id == "fullhouse2" and not room["milestones"]["fullhouse1"]["winner"]:
                return None, "1st Full House must be claimed and awarded before 2nd Full House!"
            if milestone_id == "fullhouse3" and not room["milestones"]["fullhouse2"]["winner"]:
                return None, "2nd Full House must be claimed and awarded before 3rd Full House!"
            if milestone_id == "fullhouse4" and not room["milestones"]["fullhouse3"]["winner"]:
                return None, "3rd Full House must be claimed and awarded before 4th Full House!"
            if milestone_id == "fullhouse5" and not room["milestones"]["fullhouse4"]["winner"]:
                return None, "4th Full House must be claimed and awarded before 5th Full House!"

            # Bogey Check: verify against drawn numbers
            drawn_set = set(room["drawn_numbers"])
            is_valid, required_numbers = self._verify_ticket_milestone(ticket, drawn_set, milestone_id)

            audit_entry = {
                "timestamp": datetime.now().isoformat(),
                "player_id": player_id,
                "player_name": player["name"],
                "ticket_id": ticket_id,
                "milestone_id": milestone_id,
                "milestone_name": milestone["name"],
                "valid": is_valid,
                "required_numbers": required_numbers,
                "missing_numbers": [x for x in required_numbers if x not in drawn_set]
            }
            room["claims_log"].append(audit_entry)

            if not is_valid:
                room["version"] += 1
                self.save_state()
                if milestone_id == "early5":
                    marked_count = len([x for x in ticket["numbers"] if x in drawn_set])
                    return None, f"BOGEY! Ticket #{ticket_id} has only {marked_count}/5 numbers drawn. Need at least 5 drawn numbers!"
                missing = audit_entry["missing_numbers"]
                return None, f"BOGEY! Ticket # {ticket_id} has not completed {milestone['name']}. Numbers not yet drawn: {missing}"

            # Claim is VALID! Award milestone
            winner_record = {
                "player_id": player_id,
                "player_name": player["name"],
                "ticket_id": ticket_id,
                "timestamp": datetime.now().isoformat(),
                "prize": milestone["prize"]
            }

            # If Full House 2..5, generate discount voucher!
            voucher_record = None
            if milestone_id in ("fullhouse2", "fullhouse3", "fullhouse4", "fullhouse5"):
                discount_pct = milestone.get("discount_percent", 0)
                if discount_pct > 0:
                    vcode = f"DISC-{milestone_id.upper()}-" + "".join(random.choices(string.ascii_uppercase + string.digits, k=4))
                    voucher_record = {
                        "code": vcode,
                        "player_id": player_id,
                        "player_name": player["name"],
                        "milestone": milestone["name"],
                        "discount_percent": discount_pct,
                        "created_at": datetime.now().isoformat(),
                        "redeemed": False,
                        "redeemed_by": None
                    }
                    room["vouchers"][vcode] = voucher_record
                    winner_record["voucher"] = voucher_record

            milestone["winner"] = winner_record
            room["version"] += 1
            self.save_state()
            return winner_record, None

    def _verify_ticket_milestone(self, ticket, drawn_set, milestone_id):
        r1 = ticket["row1"]
        r2 = ticket["row2"]
        r3 = ticket["row3"]
        all_nums = ticket["numbers"]

        if milestone_id == "early5":
            marked = [x for x in all_nums if x in drawn_set]
            return len(marked) >= 5, all_nums

        if milestone_id == "corners":
            corners = ticket["corners"]
            return all(x in drawn_set for x in corners), corners

        if milestone_id == "row1":
            return all(x in drawn_set for x in r1), r1

        if milestone_id == "row2":
            return all(x in drawn_set for x in r2), r2

        if milestone_id == "row3":
            return all(x in drawn_set for x in r3), r3

        if milestone_id.startswith("fullhouse"):
            return all(x in drawn_set for x in all_nums), all_nums

        return False, []

    def manual_award(self, code, ticket_id, milestone_id):
        with self.lock:
            room = self.get_room(code)
            if not room:
                return None, "Game room not found"

            milestone = room["milestones"].get(milestone_id)
            if not milestone:
                return None, "Milestone does not exist"

            # Find player owning this ticket
            found_player = None
            found_ticket = None
            for p in room["players"].values():
                for t in p["tickets"]:
                    if str(t["id"]) == str(ticket_id):
                        found_player = p
                        found_ticket = t
                        break
                if found_player:
                    break

            if not found_player:
                return None, f"Ticket #{ticket_id} not found"

            return self.claim_milestone(code, found_player["id"], ticket_id, milestone_id)

    def revoke_milestone(self, code, milestone_id):
        with self.lock:
            room = self.get_room(code)
            if not room:
                return None, "Game room not found"

            milestone = room["milestones"].get(milestone_id)
            if not milestone:
                return None, "Milestone does not exist"

            prev_winner = milestone.get("winner")
            milestone["winner"] = None
            room["version"] += 1
            self.save_state()
            return {"revoked": milestone_id, "previous_winner": prev_winner}, None

    def update_settings(self, code, settings):
        with self.lock:
            room = self.get_room(code)
            if not room:
                return None, "Game room not found"

            if "ticket_price" in settings:
                room["ticket_price"] = max(0.0, float(settings["ticket_price"]))

            if "auto_draw_interval" in settings:
                room["auto_draw_interval"] = max(2, int(settings["auto_draw_interval"]))

            if "milestones" in settings:
                for m_id, m_conf in settings["milestones"].items():
                    if m_id in room["milestones"]:
                        cur = room["milestones"][m_id]
                        if "enabled" in m_conf:
                            cur["enabled"] = bool(m_conf["enabled"])
                        if "prize" in m_conf:
                            cur["prize"] = float(m_conf["prize"])
                        if "discount_percent" in m_conf:
                            cur["discount_percent"] = max(10, min(100, int(m_conf["discount_percent"])))

            room["version"] += 1
            self.save_state()
            return room, None

    def reset_game(self, code, keep_players=True):
        with self.lock:
            room = self.get_room(code)
            if not room:
                return None, "Game room not found"

            pool = list(range(1, 91))
            random.shuffle(pool)

            room["status"] = "LOBBY"
            room["drawn_numbers"] = []
            room["remaining_numbers"] = pool
            room["current_number"] = None
            room["last_numbers"] = []
            room["claims_log"] = []

            for m in room["milestones"].values():
                m["winner"] = None

            if not keep_players:
                org_id = room.get("organiser_id")
                org_player = room["players"].get(org_id)
                room["players"] = {org_id: org_player} if org_player else {}
                if org_player:
                    org_player["tickets"] = []
                room["ticket_requests"] = []
            else:
                for p in room["players"].values():
                    p["tickets"] = []
                room["ticket_requests"] = []

            room["version"] += 1
            self.save_state()
            return room, None


# -------------------------------------------------------------
# HTTP Request Handler
# -------------------------------------------------------------
DIR_PATH = os.path.dirname(os.path.abspath(__file__))
manager = GameManager()

class TambolaHTTPHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIR_PATH, **kwargs)

    def end_headers(self):
        # Prevent caching for live APIs and enable CORS everywhere
        if self.path.startswith("/api/"):
            self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
            self.send_header("Pragma", "no-cache")
            self.send_header("Expires", "0")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
            self.send_header("Access-Control-Allow-Headers", "Content-Type, Cache-Control, Accept, Authorization")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Cache-Control, Accept, Authorization")
        self.end_headers()

    def _send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _read_body_json(self):
        length = int(self.headers.get("Content-Length", 0))
        if length <= 0:
            return {}
        raw = self.rfile.read(length).decode("utf-8")
        return json.loads(raw) if raw else {}

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        query = urllib.parse.parse_qs(parsed.query)

        # Explicitly serve index.html with correct headers
        if path in ("/", "/index.html"):
            index_path = os.path.join(DIR_PATH, "index.html")
            if os.path.exists(index_path):
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                with open(index_path, "rb") as f:
                    content = f.read()
                self.send_header("Content-Length", str(len(content)))
                self.end_headers()
                self.wfile.write(content)
                return

        if path == "/api/ip":
            ips = get_lan_ips()
            self._send_json(200, {
                "ips": ips,
                "port": PORT,
                "urls": [f"http://{ip}:{PORT}" for ip in ips]
            })
            return

        if path == "/api/room/state":
            code = query.get("room", [None])[0]
            if not code:
                self._send_json(400, {"error": "Missing room parameter"})
                return
            room = manager.get_room(code)
            if not room:
                self._send_json(404, {"error": "Room not found"})
                return

            player_id = query.get("player_id", [None])[0]
            player_data = room["players"].get(player_id) if player_id else None

            is_org = False
            if player_id and room.get("organiser_id") == player_id:
                is_org = True
            elif player_data and player_data.get("is_organiser"):
                is_org = True
            elif query.get("is_organiser", ["false"])[0].lower() == "true":
                is_org = True

            # Build safe snapshot
            snapshot = {
                "code": room["code"],
                "status": room["status"],
                "ticket_price": room["ticket_price"],
                "drawn_numbers": room["drawn_numbers"],
                "current_number": room["current_number"],
                "last_numbers": room["last_numbers"],
                "remaining_count": len(room["remaining_numbers"]),
                "drawn_count": len(room["drawn_numbers"]),
                "auto_draw_interval": room["auto_draw_interval"],
                "milestones": room["milestones"],
                "ticket_requests": room["ticket_requests"],
                "players_count": len(room["players"]),
                "players_summary": [
                    {"id": p["id"], "name": p["name"], "ticket_count": len(p["tickets"]), "is_organiser": p["is_organiser"]}
                    for p in room["players"].values()
                ],
                "vouchers": room["vouchers"],
                "claims_log": room["claims_log"][-15:],
                "version": room["version"],
                "my_player": player_data
            }
            if is_org:
                snapshot["all_players"] = room["players"]

            self._send_json(200, snapshot)
            return

        # Serve static files from directory
        super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        body = self._read_body_json()

        if path == "/api/room/create":
            org_name = body.get("organiser_name", "Organiser")
            custom_code = body.get("code")
            ticket_price = body.get("ticket_price", 50)
            room, org_id = manager.create_room(org_name, custom_code, ticket_price)
            self._send_json(200, {"success": True, "room_code": room["code"], "organiser_id": org_id, "room": room})
            return

        if path == "/api/room/join":
            code = body.get("code")
            name = body.get("name")
            if not code or not name:
                self._send_json(400, {"error": "Room code and player name are required"})
                return
            player, err = manager.join_player(code, name)
            if err:
                self._send_json(400, {"error": err})
                return
            self._send_json(200, {"success": True, "player": player})
            return

        if path == "/api/room/ticket_request":
            code = body.get("code")
            player_id = body.get("player_id")
            count = body.get("count", 1)
            voucher = body.get("voucher_code")
            req, err = manager.request_tickets(code, player_id, count, voucher)
            if err:
                self._send_json(400, {"error": err})
                return
            self._send_json(200, {"success": True, "request": req})
            return

        if path == "/api/room/ticket_action":
            code = body.get("code")
            req_id = body.get("request_id")
            approve = bool(body.get("approve", True))
            req, err = manager.action_ticket_request(code, req_id, approve)
            if err:
                self._send_json(400, {"error": err})
                return
            self._send_json(200, {"success": True, "request": req})
            return

        if path == "/api/room/ticket_action_all":
            code = body.get("code")
            approve = bool(body.get("approve", True))
            processed, err = manager.action_all_ticket_requests(code, approve=approve)
            if err:
                self._send_json(400, {"error": err})
                return
            self._send_json(200, {"success": True, "processed": processed})
            return

        if path == "/api/room/issue_tickets":
            code = body.get("code")
            player_name = body.get("player_name")
            count = body.get("count", 1)
            if not code or not player_name:
                self._send_json(400, {"error": "Room code and player name are required"})
                return
            res, err = manager.issue_direct_tickets(code, player_name, count)
            if err:
                self._send_json(400, {"error": err})
                return
            self._send_json(200, {"success": True, "result": res})
            return

        if path == "/api/room/revoke_milestone":
            code = body.get("code")
            milestone_id = body.get("milestone_id")
            res, err = manager.revoke_milestone(code, milestone_id)
            if err:
                self._send_json(400, {"error": err})
                return
            self._send_json(200, {"success": True, "result": res})
            return

        if path == "/api/room/start":
            code = body.get("code")
            room, err = manager.start_game(code)
            if err:
                self._send_json(400, {"error": err})
                return
            self._send_json(200, {"success": True, "status": room["status"]})
            return

        if path == "/api/room/pause":
            code = body.get("code")
            room, err = manager.pause_game(code)
            if err:
                self._send_json(400, {"error": err})
                return
            self._send_json(200, {"success": True, "status": room["status"]})
            return

        if path == "/api/room/resume":
            code = body.get("code")
            room, err = manager.resume_game(code)
            if err:
                self._send_json(400, {"error": err})
                return
            self._send_json(200, {"success": True, "status": room["status"]})
            return

        if path == "/api/room/draw":
            code = body.get("code")
            num, err = manager.draw_number(code)
            if err:
                self._send_json(400, {"error": err})
                return
            self._send_json(200, {"success": True, "number": num})
            return

        if path == "/api/room/claim":
            code = body.get("code")
            player_id = body.get("player_id")
            ticket_id = body.get("ticket_id")
            milestone_id = body.get("milestone_id")
            res, err = manager.claim_milestone(code, player_id, ticket_id, milestone_id)
            if err:
                self._send_json(400, {"error": err})
                return
            self._send_json(200, {"success": True, "winner": res})
            return

        if path == "/api/room/manual_award":
            code = body.get("code")
            ticket_id = body.get("ticket_id")
            milestone_id = body.get("milestone_id")
            res, err = manager.manual_award(code, ticket_id, milestone_id)
            if err:
                self._send_json(400, {"error": err})
                return
            self._send_json(200, {"success": True, "winner": res})
            return

        if path == "/api/room/update_settings":
            code = body.get("code")
            settings = body.get("settings", {})
            room, err = manager.update_settings(code, settings)
            if err:
                self._send_json(400, {"error": err})
                return
            self._send_json(200, {"success": True, "room": room})
            return

        if path == "/api/room/reset":
            code = body.get("code")
            keep_players = bool(body.get("keep_players", True))
            room, err = manager.reset_game(code, keep_players)
            if err:
                self._send_json(400, {"error": err})
                return
            self._send_json(200, {"success": True, "room": room})
            return

        self._send_json(404, {"error": "API endpoint not found"})


def run_server():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    socketserver.TCPServer.allow_reuse_address = True
    
    server_port = PORT
    httpd = None
    for attempt in range(5):
        try:
            httpd = socketserver.ThreadingTCPServer(("", server_port), TambolaHTTPHandler)
            break
        except OSError:
            server_port += 1

    ips = get_lan_ips()
    primary_ip = ips[0] if ips else "127.0.0.1"

    print("=" * 64)
    print(" 🎲 TAMBOLA / HOUSIE MULTIPLAYER SERVER ONLINE")
    print("=" * 64)
    print(f" Local Access (Host Mac):  http://localhost:{server_port}")
    print(f" Mobile / LAN Share URL:   http://{primary_ip}:{server_port}")
    if len(ips) > 1:
        for extra_ip in ips[1:]:
            print(f" Alternate LAN URL:        http://{extra_ip}:{server_port}")
    print("=" * 64)
    print(" Open the above URL on your mobile phone, iPad, or any laptop!")
    print(" Press Ctrl+C in Terminal to stop the server.\n")

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping Tambola server...")
        httpd.server_close()

if __name__ == "__main__":
    run_server()
