import os
import csv
from datetime import datetime
import pandas as pd
from config import CSV_FILE, TASKS_FILE, NOTES_FILE

def log_conversation(transcript: str, response: str, intent: str):
    """Saves telemetry interaction arrays cleanly into a CSV file tracking scheme."""
    file_exists = os.path.exists(CSV_FILE)
    try:
        with open(CSV_FILE, mode='a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            if not file_exists:
                # Proper schema layout structure [cite: 48, 51, 53, 55]
                writer.writerow(["Timestamp", "User Transcript", "AI Response", "Intent/Category"])
            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"), # Timestamp [cite: 53]
                transcript,                                    # User voice transcript [cite: 48]
                response,                                      # AI response [cite: 51]
                intent                                         # Intent/category [cite: 55]
            ])
    except IOError as e:
        print(f"[Storage Error] Failed to write to tracking database: {e}")

def read_and_sort_tasks() -> str:
    """Demonstrates advanced usage of Python Collections/Pandas to filter and sort file tracks."""
    if not os.path.exists(TASKS_FILE):
        return "You have no tasks scheduled at the moment."
    try:
        # Use Pandas for sorting/filtering data analytics
        df = pd.read_csv(TASKS_FILE)
        if df.empty:
            return "Your task list is empty."
        
        # Sorting demonstration [cite: 20, 41, 74]
        df_sorted = df.sort_values(by='timestamp', ascending=False)
        task_list = ", ".join(df_sorted['task'].head(5).tolist())
        return f"Your recent tasks are: {task_list}"
    except Exception as e:
        return f"Failed to retrieve tasks due to data read error: {str(e)}"

def save_local_note(text: str, analysis: dict) -> str:
    """Persists notes text streams and triggers conditional tasks dynamically."""
    # Isolate context content text
    note_content = text
    for phrase in ["save this note", "save a note", "store this note", "remember"]:
        if phrase in text.lower():
            note_content = text.lower().split(phrase)[-1].strip()
            break
            
    try:
        with open(NOTES_FILE, "a") as f:
            f.write(f"{datetime.now()}: {note_content}\n")
        
        # Conditional Action: If a date or timeline indicator is recognized, auto-route a calendar task 
        if analysis["entities"]["dates"]:
            with open(TASKS_FILE, "a", newline="") as f:
                writer = csv.writer(f)
                if os.stat(TASKS_FILE).st_size == 0:
                    writer.writerow(["timestamp", "task"])
                writer.writerow([datetime.now().isoformat(), f"Follow up on scheduled note: {note_content}"])
        
        return f"I have successfully stored your note locally: '{note_content}'."
    except Exception as e:
        return f"Failed to preserve note tracking details: {str(e)}"


