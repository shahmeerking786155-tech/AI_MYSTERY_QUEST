# AI Mystery Quest

A beginner-friendly detective puzzle game built with Python, Flask, SQLite, HTML, CSS, JavaScript, and optional Groq AI.

## Requirements
- Python 3.10 or newer
- Visual Studio Code

## Windows PowerShell setup
Open this folder in VS Code, then open Terminal > New Terminal.

```powershell
python --version
python -m venv venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` and add your Groq API key after `GROQ_API_KEY=`. Leave the value blank to use Demo Mode. Never share your `.env` file or upload it to GitHub.

Start the app:

```powershell
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Features
- Two sample mystery cases
- Suspect profiles and evidence collection
- Puzzle answer checking and scoring
- Optional Groq-powered hints and Detective AI chat
- Demo Mode when no API key is configured
- SQLite game history

## GitHub
```powershell
git init
git add .
git commit -m "Create AI Mystery Quest"
```
Create an empty repository on GitHub, then copy its repository URL and run:

```powershell
git branch -M main
git remote add origin YOUR_REPOSITORY_URL
git push -u origin main
```

Check that `.env` is not included in your commit.
