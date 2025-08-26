# src/tools.py
import os
import datetime as dt
from crewai.tools import BaseTool
from crewai.tools import tool
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# --- Helper function for authentication (kept separate) ---
def get_calendar_service():
    SCOPES = ["https://www.googleapis.com/auth/calendar.events"]
    creds = None
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
            creds = flow.run_local_server(port=0)
        with open("token.json", "w") as token:
            token.write(creds.to_json())
    return build("calendar", "v3", credentials=creds)

# --- The new function-based tool ---
@tool("Google Calendar Event Creator")
def create_calendar_event(event_details: dict) -> str:
    """
    Creates a new event in Google Calendar.
    Input must be a dictionary with 'summary', 'start_time', 'end_time', and optionally 'attendees'.
    """
    try:
        service = get_calendar_service()
        event = {
            "summary": event_details.get("summary"),
            "start": {"dateTime": event_details.get("start_time"), "timeZone": "Asia/Kolkata"},
            "end": {"dateTime": event_details.get("end_time"), "timeZone": "Asia/Kolkata"},
            "attendees": [{"email": email} for email in event_details.get("attendees", [])],
        }
        created_event = service.events().insert(calendarId="primary", body=event).execute()
        return f"Event created successfully! View it here: {created_event.get('htmlLink')}"
    
    except Exception as e:
        return f"Failed to create event. Error: {e}"