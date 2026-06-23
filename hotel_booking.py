"""
╔══════════════════════════════════════════════════════════════╗
║              HOTEL BOOKING SYSTEM                            ║
║         Build • Learn • Grow                                 ║
╚══════════════════════════════════════════════════════════════╝
"""

import os
import json
import datetime

# ─────────────────────────────────────────────
#  FILE PATHS
# ─────────────────────────────────────────────
DATA_DIR      = os.path.join(os.path.dirname(__file__), "data")
ROOMS_FILE    = os.path.join(DATA_DIR, "rooms.json")
BOOKINGS_FILE = os.path.join(DATA_DIR, "bookings.json")
CUSTOMERS_FILE= os.path.join(DATA_DIR, "customers.json")

# ─────────────────────────────────────────────
#  COLOUR HELPERS  (gracefully degrade if not supported)
# ─────────────────────────────────────────────
GREEN  = "\033[92m"
YELLOW = "\033[93m"
RED    = "\033[91m"
CYAN   = "\033[96m"
BOLD   = "\033[1m"
RESET  = "\033[0m"

def clr(text, colour): return f"{colour}{text}{RESET}"

# ─────────────────────────────────────────────
#  FILE HELPERS
# ─────────────────────────────────────────────
def _ensure_data_dir():
    os.makedirs(DATA_DIR, exist_ok=True)

def _load(path):
    _ensure_data_dir()
    if not os.path.exists(path):
        return []
    with open(path, "r") as f:
        return json.load(f)

def _save(path, data):
    _ensure_data_dir()
    with open(path, "w") as f:
        json.dump(data, f, indent=4)

# ─────────────────────────────────────────────
#  UTILITY
# ─────────────────────────────────────────────
def clear():
    os.system("cls" if os.name == "nt" else "clear")

def pause():
    input(clr("\n  Press Enter to continue…", CYAN))

def header(title):
    clear()
    width = 60
    print(clr("═" * width, CYAN))
    print(clr(f"  🏨  HOTEL BOOKING SYSTEM  │  {title}", BOLD))
    print(clr("═" * width, CYAN))

def next_id(records):
    if not records:
        return 1
    return max(r["id"] for r in records) + 1

def get_input(prompt, required=True, input_type=str, choices=None):
    """Validated input helper."""
    while True:
        raw = input(f"  {prompt}: ").strip()
        if required and not raw:
            print(clr("  ⚠  This field is required.", YELLOW))
            continue
        if not raw and not required:
            return None
        try:
            value = input_type(raw)
        except ValueError:
            print(clr(f"  ⚠  Expected {input_type.__name__}.", YELLOW))
            continue
        if choices and value not in choices:
            print(clr(f"  ⚠  Choose from: {', '.join(map(str, choices))}", YELLOW))
            continue
        return value

def date_input(prompt):
    """Accept date in DD-MM-YYYY."""
    while True:
        raw = input(f"  {prompt} (DD-MM-YYYY): ").strip()
        try:
            d = datetime.datetime.strptime(raw, "%d-%m-%Y").date()
            return d.strftime("%d-%m-%Y")
        except ValueError:
            print(clr("  ⚠  Invalid date. Use DD-MM-YYYY.", YELLOW))

def parse_date(s):
    return datetime.datetime.strptime(s, "%d-%m-%Y").date()

# ─────────────────────────────────────────────
#  DASHBOARD
# ─────────────────────────────────────────────
def dashboard():
    header("DASHBOARD")
    rooms    = _load(ROOMS_FILE)
    bookings = _load(BOOKINGS_FILE)
    today    = datetime.date.today().strftime("%d-%m-%Y")

    total_rooms   = len(rooms)
    booked_rooms  = len([r for r in rooms if r.get("status") == "Booked"])
    avail_rooms   = total_rooms - booked_rooms
    today_bookings= len([b for b in bookings if b.get("check_in") == today])

    print()
    print(clr("  ┌─────────────┬─────────────┬─────────────┬─────────────┐", CYAN))
    print(clr("  │ TOTAL ROOMS │ BOOKED ROOMS│ AVAIL. ROOMS│TODAY BOOKING│", CYAN))
    print(clr("  ├─────────────┼─────────────┼─────────────┼─────────────┤", CYAN))
    print(clr(f"  │     🛏  {total_rooms:<4} │    📋 {booked_rooms:<5} │    ✅ {avail_rooms:<5} │    📅 {today_bookings:<5} │", BOLD))
    print(clr("  └─────────────┴─────────────┴─────────────┴─────────────┘", CYAN))

    # Recent bookings
    print(clr("\n  RECENT BOOKINGS (last 5)", BOLD))
    print(clr("  " + "─"*56, CYAN))
    fmt = "  {:<4} {:<18} {:<8} {:<12} {:<12} {}"
    print(clr(fmt.format("ID", "Guest Name", "Room No", "Check-in", "Check-out", "Status"), BOLD))
    print(clr("  " + "─"*56, CYAN))

    recent = bookings[-5:][::-1]
    if not recent:
        print("  No bookings yet.")
    for b in recent:
        status = b.get("status", "")
        colour = GREEN if status == "Confirmed" else (YELLOW if status == "Checked-in" else RED)
        print(fmt.format(
            b["id"], b["guest_name"][:17], b["room_no"],
            b["check_in"], b["check_out"], clr(status, colour)
        ))
    pause()

# ─────────────────────────────────────────────
#  ROOMS
# ─────────────────────────────────────────────
def add_room():
    header("ADD ROOM")
    rooms = _load(ROOMS_FILE)
    print()
    room_no   = get_input("Room Number (e.g. 101)", input_type=int)
    if any(r["room_no"] == room_no for r in rooms):
        print(clr(f"  ⚠  Room {room_no} already exists!", YELLOW))
        pause(); return
    room_type = get_input("Room Type (Single/Double/Suite)",
                          choices=["Single","Double","Suite"])
    price     = get_input("Price per night (₹)", input_type=float)
    floor     = get_input("Floor number", input_type=int)

    rooms.append({"id": next_id(rooms), "room_no": room_no,
                  "type": room_type, "price": price,
                  "floor": floor, "status": "Available"})
    _save(ROOMS_FILE, rooms)
    print(clr(f"\n  ✅  Room {room_no} added successfully!", GREEN))
    pause()

def view_all_rooms():
    header("ALL ROOMS")
    rooms = _load(ROOMS_FILE)
    print()
    if not rooms:
        print("  No rooms found. Add rooms first.")
        pause(); return
    fmt = "  {:<4} {:<8} {:<10} {:<10} {:<6} {}"
    print(clr(fmt.format("ID", "Room No", "Type", "Price(₹)", "Floor", "Status"), BOLD))
    print(clr("  " + "─"*52, CYAN))
    for r in rooms:
        colour = GREEN if r["status"] == "Available" else RED
        print(fmt.format(r["id"], r["room_no"], r["type"],
                         f"{r['price']:.0f}", r["floor"],
                         clr(r["status"], colour)))
    pause()

def check_availability():
    header("CHECK AVAILABILITY")
    rooms = _load(ROOMS_FILE)
    print()
    room_type = get_input("Room Type to check (Single/Double/Suite/All)",
                          choices=["Single","Double","Suite","All"])
    check_in  = date_input("Desired Check-in Date")
    check_out = date_input("Desired Check-out Date")
    if parse_date(check_in) >= parse_date(check_out):
        print(clr("  ⚠  Check-out must be after check-in.", RED))
        pause(); return

    bookings = _load(BOOKINGS_FILE)
    # rooms occupied during that period
    occupied = set()
    for b in bookings:
        if b["status"] in ("Confirmed","Checked-in"):
            bi, bo = parse_date(b["check_in"]), parse_date(b["check_out"])
            ri, ro = parse_date(check_in),       parse_date(check_out)
            if not (ro <= bi or ri >= bo):
                occupied.add(b["room_no"])

    available = [r for r in rooms
                 if r["room_no"] not in occupied
                 and (room_type == "All" or r["type"] == room_type)]

    print()
    if not available:
        print(clr("  ❌  No rooms available for the selected dates.", RED))
    else:
        print(clr(f"  ✅  {len(available)} room(s) available:\n", GREEN))
        fmt = "  {:<8} {:<10} {:<10} {}"
        print(clr(fmt.format("Room No", "Type", "Price(₹)", "Floor"), BOLD))
        print(clr("  " + "─"*36, CYAN))
        for r in available:
            print(fmt.format(r["room_no"], r["type"], f"{r['price']:.0f}", r["floor"]))
    pause()

# ─────────────────────────────────────────────
#  BOOKINGS
# ─────────────────────────────────────────────
def book_room():
    header("BOOK A ROOM")
    rooms    = _load(ROOMS_FILE)
    bookings = _load(BOOKINGS_FILE)
    customers= _load(CUSTOMERS_FILE)
    print()

    guest_name = get_input("Guest Name")
    phone      = get_input("Phone Number")
    room_no    = get_input("Room Number to Book", input_type=int)

    room = next((r for r in rooms if r["room_no"] == room_no), None)
    if not room:
        print(clr("  ⚠  Room not found.", YELLOW)); pause(); return
    if room["status"] == "Booked":
        print(clr("  ⚠  Room is already booked.", RED)); pause(); return

    check_in  = date_input("Check-in Date")
    check_out = date_input("Check-out Date")
    if parse_date(check_in) >= parse_date(check_out):
        print(clr("  ⚠  Check-out must be after check-in.", RED)); pause(); return

    nights = (parse_date(check_out) - parse_date(check_in)).days
    total  = nights * room["price"]

    print(clr(f"\n  💰  Total Amount: ₹{total:.0f}  ({nights} night(s) × ₹{room['price']:.0f})", BOLD))
    confirm = get_input("Confirm booking? (yes/no)", choices=["yes","no"])
    if confirm != "yes":
        print("  Booking cancelled."); pause(); return

    booking_id = next_id(bookings)
    bookings.append({
        "id": booking_id, "guest_name": guest_name,
        "phone": phone,   "room_no": room_no,
        "check_in": check_in, "check_out": check_out,
        "nights": nights, "total": total, "status": "Confirmed"
    })
    room["status"] = "Booked"

    # Add/update customer
    cust = next((c for c in customers if c["phone"] == phone), None)
    if not cust:
        customers.append({"id": next_id(customers), "name": guest_name,
                          "phone": phone, "bookings": [booking_id]})
    else:
        cust["bookings"].append(booking_id)

    _save(BOOKINGS_FILE, bookings)
    _save(ROOMS_FILE, rooms)
    _save(CUSTOMERS_FILE, customers)

    print(clr(f"\n  ✅  Booking #{booking_id} confirmed for {guest_name}!", GREEN))
    pause()

def view_all_bookings():
    header("ALL BOOKINGS")
    bookings = _load(BOOKINGS_FILE)
    print()
    if not bookings:
        print("  No bookings found."); pause(); return

    fmt = "  {:<4} {:<18} {:<8} {:<12} {:<12} {:<10} {}"
    print(clr(fmt.format("ID","Guest Name","Room No","Check-in","Check-out","Total(₹)","Status"), BOLD))
    print(clr("  " + "─"*72, CYAN))
    for b in bookings:
        colour = GREEN if b["status"]=="Confirmed" else (YELLOW if b["status"]=="Checked-in" else RED)
        print(fmt.format(b["id"], b["guest_name"][:17], b["room_no"],
                         b["check_in"], b["check_out"],
                         f"{b.get('total',0):.0f}", clr(b["status"], colour)))
    pause()

# ─────────────────────────────────────────────
#  CUSTOMERS
# ─────────────────────────────────────────────
def manage_customers():
    header("MANAGE CUSTOMERS")
    customers = _load(CUSTOMERS_FILE)
    print()
    if not customers:
        print("  No customers found."); pause(); return

    fmt = "  {:<4} {:<20} {:<15} {}"
    print(clr(fmt.format("ID","Name","Phone","Booking IDs"), BOLD))
    print(clr("  " + "─"*52, CYAN))
    for c in customers:
        bids = ", ".join(map(str, c.get("bookings",[])))
        print(fmt.format(c["id"], c["name"][:19], c["phone"], bids))
    pause()

# ─────────────────────────────────────────────
#  UPDATE RECORD
# ─────────────────────────────────────────────
def update_record():
    header("UPDATE RECORD")
    print()
    print("  Update which record?")
    print("  1. Booking Status")
    print("  2. Room Price")
    print("  3. Customer Phone")
    choice = get_input("Enter choice (1-3)", input_type=int, choices=[1,2,3])

    if choice == 1:
        bookings = _load(BOOKINGS_FILE)
        bid = get_input("Booking ID to update", input_type=int)
        b = next((x for x in bookings if x["id"]==bid), None)
        if not b:
            print(clr("  ⚠  Booking not found.", YELLOW)); pause(); return
        new_status = get_input("New Status (Confirmed/Checked-in/Checked-out/Cancelled)",
                               choices=["Confirmed","Checked-in","Checked-out","Cancelled"])
        b["status"] = new_status
        if new_status == "Checked-out":
            rooms = _load(ROOMS_FILE)
            for r in rooms:
                if r["room_no"] == b["room_no"]:
                    r["status"] = "Available"
            _save(ROOMS_FILE, rooms)
        _save(BOOKINGS_FILE, bookings)
        print(clr(f"  ✅  Booking #{bid} status updated to '{new_status}'.", GREEN))

    elif choice == 2:
        rooms = _load(ROOMS_FILE)
        rno   = get_input("Room Number", input_type=int)
        r = next((x for x in rooms if x["room_no"]==rno), None)
        if not r:
            print(clr("  ⚠  Room not found.", YELLOW)); pause(); return
        r["price"] = get_input("New Price per night (₹)", input_type=float)
        _save(ROOMS_FILE, rooms)
        print(clr(f"  ✅  Room {rno} price updated.", GREEN))

    elif choice == 3:
        customers = _load(CUSTOMERS_FILE)
        cid = get_input("Customer ID", input_type=int)
        c = next((x for x in customers if x["id"]==cid), None)
        if not c:
            print(clr("  ⚠  Customer not found.", YELLOW)); pause(); return
        c["phone"] = get_input("New Phone Number")
        _save(CUSTOMERS_FILE, customers)
        print(clr(f"  ✅  Customer #{cid} phone updated.", GREEN))

    pause()

# ─────────────────────────────────────────────
#  DELETE RECORD
# ─────────────────────────────────────────────
def delete_record():
    header("DELETE RECORD")
    print()
    print("  Delete which record?")
    print("  1. Booking")
    print("  2. Room")
    print("  3. Customer")
    choice = get_input("Enter choice (1-3)", input_type=int, choices=[1,2,3])

    if choice == 1:
        bookings = _load(BOOKINGS_FILE)
        bid = get_input("Booking ID to delete", input_type=int)
        b = next((x for x in bookings if x["id"]==bid), None)
        if not b:
            print(clr("  ⚠  Booking not found.", YELLOW)); pause(); return
        confirm = get_input(f"Delete booking #{bid} for '{b['guest_name']}'? (yes/no)",
                            choices=["yes","no"])
        if confirm == "yes":
            bookings.remove(b)
            rooms = _load(ROOMS_FILE)
            for r in rooms:
                if r["room_no"] == b["room_no"] and b["status"] != "Checked-out":
                    r["status"] = "Available"
            _save(ROOMS_FILE, rooms)
            _save(BOOKINGS_FILE, bookings)
            print(clr(f"  ✅  Booking #{bid} deleted.", GREEN))

    elif choice == 2:
        rooms = _load(ROOMS_FILE)
        rno   = get_input("Room Number to delete", input_type=int)
        r = next((x for x in rooms if x["room_no"]==rno), None)
        if not r:
            print(clr("  ⚠  Room not found.", YELLOW)); pause(); return
        if r["status"] == "Booked":
            print(clr("  ⚠  Cannot delete a booked room.", RED)); pause(); return
        confirm = get_input(f"Delete room {rno}? (yes/no)", choices=["yes","no"])
        if confirm == "yes":
            rooms.remove(r)
            _save(ROOMS_FILE, rooms)
            print(clr(f"  ✅  Room {rno} deleted.", GREEN))

    elif choice == 3:
        customers = _load(CUSTOMERS_FILE)
        cid = get_input("Customer ID to delete", input_type=int)
        c = next((x for x in customers if x["id"]==cid), None)
        if not c:
            print(clr("  ⚠  Customer not found.", YELLOW)); pause(); return
        confirm = get_input(f"Delete customer '{c['name']}'? (yes/no)", choices=["yes","no"])
        if confirm == "yes":
            customers.remove(c)
            _save(CUSTOMERS_FILE, customers)
            print(clr(f"  ✅  Customer #{cid} deleted.", GREEN))

    pause()

# ─────────────────────────────────────────────
#  REPORTS
# ─────────────────────────────────────────────
def reports():
    header("REPORTS")
    rooms    = _load(ROOMS_FILE)
    bookings = _load(BOOKINGS_FILE)
    print()

    total_revenue  = sum(b.get("total", 0) for b in bookings if b["status"] != "Cancelled")
    confirmed      = len([b for b in bookings if b["status"] == "Confirmed"])
    checked_in     = len([b for b in bookings if b["status"] == "Checked-in"])
    checked_out    = len([b for b in bookings if b["status"] == "Checked-out"])
    cancelled      = len([b for b in bookings if b["status"] == "Cancelled"])
    avail_rooms    = len([r for r in rooms if r["status"] == "Available"])
    booked_rooms   = len([r for r in rooms if r["status"] == "Booked"])

    print(clr("  ── BOOKING SUMMARY ──────────────────────", BOLD))
    print(f"  Total Bookings   : {len(bookings)}")
    print(f"  Confirmed        : {clr(confirmed, GREEN)}")
    print(f"  Checked-in       : {clr(checked_in, YELLOW)}")
    print(f"  Checked-out      : {confirmed}")
    print(f"  Cancelled        : {clr(cancelled, RED)}")
    print()
    print(clr("  ── ROOM SUMMARY ─────────────────────────", BOLD))
    print(f"  Total Rooms      : {len(rooms)}")
    print(f"  Available        : {clr(avail_rooms, GREEN)}")
    print(f"  Booked           : {clr(booked_rooms, RED)}")
    print()
    print(clr("  ── REVENUE ──────────────────────────────", BOLD))
    print(clr(f"  Total Revenue    : ₹{total_revenue:,.0f}", GREEN))
    pause()

# ─────────────────────────────────────────────
#  MAIN MENU
# ─────────────────────────────────────────────
MENU = [
    ("Dashboard",        dashboard),
    ("View All Rooms",   view_all_rooms),
    ("Add Room",         add_room),
    ("Check Availability", check_availability),
    ("Book Room",        book_room),
    ("View All Bookings",view_all_bookings),
    ("Manage Customers", manage_customers),
    ("Update Record",    update_record),
    ("Delete Record",    delete_record),
    ("Reports",          reports),
]

def main():
    _ensure_data_dir()
    while True:
        header("MAIN MENU")
        print()
        for i, (label, _) in enumerate(MENU, 1):
            print(f"  {clr(str(i).rjust(2), CYAN)}.  {label}")
        print(f"\n  {clr('0', CYAN)}.  Exit")
        print()
        raw = input("  Enter your choice: ").strip()
        if raw == "0":
            clear()
            print(clr("\n  Thank you for using Hotel Booking System! 🏨\n", GREEN))
            break
        try:
            idx = int(raw)
            if 1 <= idx <= len(MENU):
                MENU[idx-1][1]()
            else:
                print(clr("  ⚠  Invalid choice.", YELLOW))
        except ValueError:
            print(clr("  ⚠  Please enter a number.", YELLOW))

if __name__ == "__main__":
    main()
