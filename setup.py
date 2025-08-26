from setuptools import setup, find_packages

setup(
    name="meeting-workflow-automation",
    version="0.2.0",
    packages=find_packages(),
    install_requires=[
        "openai-whisper",
        "google-generativeai",
        "python-dotenv",
        "ics",
        "streamlit",
        "pandas",
        "tzdata",
    ],
)
