# src/crew.py

import os
from crewai import Agent, Task, Crew, Process
from langchain_community.chat_models import ChatLiteLLM
from src.tools import create_calendar_event

# --- LLM Configuration ---
llm = ChatLiteLLM(
    model="gemini/gemini-1.5-pro-latest",
    api_key=os.getenv("GOOGLE_API_KEY")
)

# --- Agents ---
meeting_analyst = Agent(
    role="Meticulous Meeting Analyst",
    goal="Analyze meeting transcripts to extract a concise summary and all actionable tasks. You must be extremely accurate and self-critical, ensuring all extracted tasks are for unresolved issues.",
    backstory="You are an expert meeting analyst known for your precision. You not only summarize discussions but also validate every extracted action item against the transcript to ensure it's a real, pending task.",
    llm=llm,
    verbose=True,
    allow_delegation=False,
)

scheduling_assistant = Agent(
    role="Scheduling Assistant",
    goal="Take a list of action items and create Google Calendar events for each one. Ensure all necessary details like title and time are included.",
    backstory="You are a highly efficient assistant who manages schedules for a busy team. You are an expert at using tools to create calendar events accurately.",
    llm=llm,
    tools=[create_calendar_event],
    verbose=True,
    allow_delegation=False,
)

# --- Tasks & Crew Definition ---
def create_crew(transcript: str):

    analysis_task = Task(
        description=f"""
        Your first step is to analyze the transcript to find and extract the exact **meeting date**.
        Your second step is to create a concise summary of the meeting.
        Your third step is to extract all actionable tasks into a JSON object.

        **CRITICAL INSTRUCTIONS FOR TASK ACCURACY (Read First!):**
        - Only extract tasks for actions that are still pending. **Do not create tasks for items that were solved during the meeting.**

        **--- EXAMPLE OF WHAT TO AVOID ---**
        - Transcript Snippet: "CEO: We need to find two volunteers. Mayor: Great, Councillor A and Councillor B will do it. Councillors: We agree."
        - Incorrect Task: Making a task to "Find two volunteers".
        - Reason: This is incorrect because the need for volunteers was **resolved** within the conversation.
        **--- END OF EXAMPLE ---**

        **CRITICAL INSTRUCTIONS FOR JSON STRUCTURE:**
        - The JSON object must have two keys: "summary" and "tasks".
        - Each object in the "tasks" list must have the following keys: "task" (a short title), "description" (a detailed explanation), "assigned_to" (the person or group responsible), and "due_date" (an object with start and end times).

        **CRITICAL INSTRUCTIONS FOR TASK DEADLINES:**
        - Every single task you create MUST have a due_date.
        - Use the **meeting date you extracted** from the transcript as the baseline for all calculations.
        - Scan the transcript carefully for any explicit deadline for the task (e.g., "by next month," "at the September meeting," "booked for November 13th").
        - If you find an explicit deadline, use that exact date.
        - If and ONLY IF no explicit deadline is mentioned, you MUST set a default deadline of **30 days after the extracted meeting date**. This is a mandatory rule.
        - Format the `start_time` as the beginning of the deadline day (YYYY-MM-DDT09:00:00) and the `end_time` as the end of the day (YYYY-MM-DDT17:00:00).

        Transcript:
        ---
        {transcript}
        ---
        """,
        expected_output="A JSON object with a 'summary' and a 'tasks' list, where every task has a calculated due_date and no tasks are created for issues that were resolved in the meeting.",
        agent=meeting_analyst,
    )

    scheduling_task = Task(
        description="For each action item in the JSON from the previous step, use the Calendar Tool to create a Google Calendar event.",
        expected_output="Confirmation messages for each event created.",
        agent=scheduling_assistant,
        context=[analysis_task],
    )

    meeting_crew = Crew(
        agents=[meeting_analyst, scheduling_assistant],
        tasks=[analysis_task, scheduling_task],
        process=Process.sequential,
        verbose=True,
    )
    return meeting_crew