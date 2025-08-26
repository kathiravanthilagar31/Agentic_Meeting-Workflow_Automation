# 1. Use a specific, stable Python runtime as a parent image
FROM python:3.10-bookworm

# 2. Set the working directory in the container
WORKDIR /app

# 3. Install system dependencies (FFmpeg for Whisper)
# This is a critical step for our application to function
RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg

# 4. Copy the requirements file and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the rest of the application files
COPY . .

# 6. Create a non-root user for security (best practice)
RUN groupadd -r appuser && useradd -r -g appuser -m appuser

# 7. Give the new user permissions to the application directory
RUN chown -R appuser:appuser /app

# 8. Switch to the non-root user before running the application
USER appuser

# 9. Expose the port the app will run on
EXPOSE 8080

# 10. Set the command to run the app using Uvicorn, the standard server for FastAPI
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8080"]