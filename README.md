# 🚀 Agentic Meeting Workflow Automation

This backend service automates your entire post-meeting workflow by transcribing meeting audio, generating concise summaries, extracting actionable tasks, and creating Google Calendar events.

-----

## ✨ Features

  * **Full-Stack Automation:** Handles the entire process from a raw audio file to a scheduled calendar event.

  * **AI-Powered Transcription:** Uses OpenAI's Whisper model for accurate audio-to-text conversion.

  * **Intelligent AI Agents:** A CrewAI-powered system uses a **Meticulous Analyst Agent** to summarize the transcript and extract tasks, and a **Scheduling Assistant Agent** to create calendar events.

  * **Dynamic Deadlines:** Automatically identifies explicit deadlines or sets a smart default of 30 days if none is found.

  * **FastAPI Backend:** A robust and scalable API built with FastAPI to handle file uploads and orchestrate the workflow.

  * **Front-End Integration:** The API serves a basic HTML page, providing a simple way to interact with the service.

-----

## 💻 Tech Stack

  * **Web Framework:** FastAPI

  * **Orchestration:** CrewAI

  * **Language Models:** Google Gemini 1.5 Pro

  * **Transcription:** OpenAI Whisper

  * **APIs:** Google Calendar API

  * **Deployment:** Python, Docker, Google Cloud Run

-----

## 🛠️ Local Setup

To get this project running on your local machine, follow these steps.

### 1\. Clone the Repository:

```bash
git clone git@github.com:kathiravanthilagar31/Agentic_Meeting-Workflow_Automation.git
cd Agentic_Meeting-Workflow_Automation
```

### 2\. Create a Virtual Environment:

It is highly recommended to use a virtual environment to manage project dependencies.

For Windows:

```bash
python -m venv venv
.\venv\Scripts\activate
```

For macOS/Linux:

```bash
python -m venv venv
source venv/bin/activate
```

### 3\. Install Dependencies:

Install all the required Python packages from the `requirements.txt` file.

```bash
pip install -r requirements.txt
```

### 4\. Configure Credentials:

  * **Google Calendar API:** Follow the instructions in the `⚙️ Configuration` section below to create `credentials.json` and generate `token.json`.

  * **Google Gemini API:** Create a `.env` file in the root directory and add your API key: `GOOGLE_API_KEY="your-google-api-key"`

-----

## ⚙️ Configuration

The application requires credentials for both Google Calendar and the Gemini model.

  * **Google Calendar:** You need to enable the Google Calendar API in your GCP project and download the OAuth 2.0 Client ID `credentials.json` file. The first time you run the application, it will open a browser to authenticate and create a `token.json` file.
  * **Environment Variables:** Your Gemini API key is loaded from the `.env` file for secure access.

-----

## 🚀 Usage

Once the local setup is complete, you can run the application:

```bash
uvicorn app:app --reload
```

This will start the local server. You can then access the front-end at `localhost:8000`.

-----

## 📝 Project Structure

  * `app.py`: The main FastAPI application file.
  * `requirements.txt`: Python dependencies.
  * `src/`:
      * `crew.py`: Defines the CrewAI agents and their tasks.
      * `helper.py`: Contains utility functions for transcription and file handling.
      * `tools.py`: Houses the custom tool for interacting with the Google Calendar API.
  * `static/`:
      * `index.html`: The user interface for the application.