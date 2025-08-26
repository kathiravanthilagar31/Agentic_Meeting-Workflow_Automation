import os
import json
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from src.helper import transcribe_audio
from src.crew import create_crew
import uvicorn

load_dotenv()

app = FastAPI(
    title="Agentic Meeting Workflow API",
    description="An API to process meeting audio, generate summaries and tasks, and create calendar events."
)

# This allows our HTML page to make requests to our backend API.
origins = ["*"] # For development, allow all origins. For production, restrict this.

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# -------------------------

# --- The root endpoint serves your index.html file ---
@app.get("/")
async def read_index():
    """Serves the main index.html file."""
    return FileResponse('static/index.html')
# -----------------------------------------------------------------

@app.post("/process-meeting/")
async def process_meeting_endpoint(file: UploadFile = File(...)):
    """
    This endpoint accepts an audio file, runs the workflow, and returns the results.
    """
    # ... (This function remains the same as before)
    if not file.content_type in ["audio/mpeg", "audio/wav", "text/plain"]:
        raise HTTPException(status_code=400, detail="Invalid file type.")

    temp_file_path = f"temp_{file.filename}"
    with open(temp_file_path, "wb") as buffer:
        buffer.write(await file.read())
    try:
        if file.content_type == "text/plain":
            from src.helper import read_text_file
            transcript = read_text_file(temp_file_path)
        else:
            transcript = transcribe_audio(temp_file_path)

        meeting_crew = create_crew(transcript)
        result = meeting_crew.kickoff()
        analyst_output_raw = result.tasks_output[0].raw
        cleaned_json_string = analyst_output_raw.strip().replace("```json", "").replace("```", "")
        data = json.loads(cleaned_json_string)
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred during the workflow: {str(e)}")
    finally:
        if os.path.exists(temp_file_path):
            os.remove(temp_file_path)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000,reload=True)