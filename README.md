# Quizly Backend

Quizly turns YouTube videos into quizzes. The backend downloads the audio of a
video, converts it to text with Whisper AI and creates a quiz with 10 questions
using Gemini Flash. It is built with Django and Django REST Framework.

## Features

- Registration, login and logout with JWT in HttpOnly cookies
- Create a quiz from a YouTube link
- View, edit and delete your own quizzes
- Manage quizzes and questions in the admin panel

## Requirements

- Python 3.12 or higher
- **FFMPEG must be installed globally** (needed by Whisper AI)
- A free Gemini API key: https://ai.google.dev/

Install FFMPEG:

- Linux: `sudo apt install ffmpeg`
- macOS: `brew install ffmpeg`
- Windows: `winget install --id Gyan.FFmpeg -e --source winget`

## Installation

```bash
git clone https://github.com/AnnesMuhamed/Quizly.git
cd Quizly
python3 -m venv env
source env/bin/activate
pip install -r requirements.txt
```

On Windows, activate with `env\Scripts\activate`.

Create a `.env` file next to `manage.py`:

```
SECRET_KEY='your_secret_key'
GEMINI_API_KEY='your_gemini_api_key'
```

Start the project:

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Frontend

Open the frontend with Live Server at `http://127.0.0.1:5500`.
Use `127.0.0.1` and not `localhost`, otherwise the cookies do not work.

## Notes

- The first quiz takes longer, because Whisper downloads its model (about 1.5 GB).
- Creating a quiz can take a few minutes. Short videos are faster.
