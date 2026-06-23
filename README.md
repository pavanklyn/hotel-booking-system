# 🏨 Hotel Booking System

> **Build • Learn • Grow**  
> A simple console-based project to manage hotel bookings efficiently.

---

## 📋 Description

A fully functional console-based Hotel Booking System built in Python.  
This system allows:
- Adding rooms
- Managing customers
- Checking availability
- Booking rooms
- Viewing bookings
- Updating and deleting records securely
- File handling (Save & Load via JSON)

---

## ✅ Features

| Feature             | Description                                      |
|---------------------|--------------------------------------------------|
| ➕ Add Room          | Add a new room with type, price, and floor info  |
| 🛏 View All Rooms    | List all rooms with their current status         |
| 🔍 Check Availability| Find available rooms for specific dates          |
| 📅 Book Room         | Book a room for a guest with date validation     |
| 📋 View All Bookings  | View all bookings with status and details        |
| 👤 Manage Customers  | View all registered customers and their bookings |
| ✏️ Update Record     | Update booking status, room price, customer info |
| 🗑 Delete Record      | Safely delete bookings, rooms, or customers      |
| 📊 Reports           | Revenue and booking statistics                   |
| 💾 File Handling      | All data is auto-saved to JSON files             |

---

## 🚀 How to Run

### Requirements
- Python 3.7 or higher
- No external libraries needed (uses only built-in modules)

### Steps

```bash
# 1. Navigate to the project folder
cd hotel_booking_system

# 2. Run the program
python hotel_booking.py
```

---

## 📁 Project Structure

```
hotel_booking_system/
│
├── hotel_booking.py      ← Main program file
├── README.md             ← This file
└── data/                 ← Auto-created on first run
    ├── rooms.json        ← Room records
    ├── bookings.json     ← Booking records
    └── customers.json    ← Customer records
```

---

## 🖥 Menu Overview

```
  1.  Dashboard
  2.  View All Rooms
  3.  Add Room
  4.  Check Availability
  5.  Book Room
  6.  View All Bookings
  7.  Manage Customers
  8.  Update Record
  9.  Delete Record
 10.  Reports
  0.  Exit
```

---

## 💡 Usage Tips

- Date format: **DD-MM-YYYY** (e.g., `23-06-2026`)
- Room types: `Single`, `Double`, `Suite`
- All data is automatically saved; you can stop and resume anytime.
- The `data/` folder is created automatically on first run.

---

## 📌 Tech Stack

- **Language:** Python 3
- **Storage:** JSON files (no database required)
- **UI:** Console/Terminal with ANSI colour codes

---

*Developed as a portfolio project – Build • Learn • Grow 🚀*
