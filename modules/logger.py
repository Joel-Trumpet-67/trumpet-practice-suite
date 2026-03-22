import os
import datetime
from utils.storage import load_json, save_json
from utils.display import print_header, print_success, print_info, print_divider, print_error, prompt

SESSIONS_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "sessions.json")

def log_session():
    print_header("Log New Session")

    date_str = datetime.date.today().strftime("%Y-%m-%d")
    print_info(f"Today's date: {date_str}")

    try:
        duration = int(prompt("How many minutes did you practice today?"))
        if duration <= 0:
            print_error("Duration must be a positive integer.")
            return
    except ValueError:
        print_error("Invalid input. Please enter a number.")
        return
    
    notes = prompt("Any notes about today's session? (optional - press Enter to skip)")

    session = {
        "date": date_str,
        "duration_minutes": duration,
        "notes": notes.strip()if notes.strip() else None
    }

    sessions = load_json(SESSIONS_FILE, default=[])
    sessions.append(session)
    save_json(SESSIONS_FILE, sessions)

    print_success(f"Session Logged! {duration} minutes on {date_str}.")

def view_sessions():
    print_header("Practice Sessions")

    sessions = load_json(SESSIONS_FILE, default=[])

    if not sessions:
        print_info("No sessions logged yet. Start practicing and log your first session!")
        return
    
    total_minutes = sum(s.get("duration_minutes", 0) for s in sessions)
    hours, mins = divmod(total_minutes, 60)

    print_info(f"Total sessions: {len(sessions)}")
    print_info(f"Total practice time: {hours} hours and {mins} minutes")
    print_divider()

    recent = sessions[-10:]  # Show last 10 sessions
    for s in reversed(recent):
        date = s.get("date", "Unknown Date")
        duration = s.get("duration_minutes", 0)
        notes = s.get("notes", "")
        note_str = f" -- {notes}" if notes else ""
        print(f"  {date} | {duration:3d} mins{note_str}")

    if len(sessions) > 10:
        print_info(f"... and {len(sessions) - 10} more sessions logged.")
