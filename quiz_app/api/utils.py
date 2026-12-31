import json
from google import genai

import yt_dlp
import whisper

QUIZ_PROMPT = """
Based on the following transcript, generate a quiz in valid JSON format.
The quiz must follow this exact structure:
{{
  "title": "Create a concise quiz title based on the topic of the transcript.",
  "description": "Summarize the transcript in no more than 150 characters. Do not include any quiz questions or answers.",
  "questions": [
    {{
      "question_title": "The question goes here.",
      "question_options": ["Option A", "Option B", "Option C", "Option D"],
      "answer": "The correct answer from the above options"
    }},
    ...
    (exactly 10 questions)
  ]
}}
Requirements:
- Place the correct answer at a random position in 'question_options'.
- Each question must have exactly 4 distinct answer options.
- Only one correct answer is allowed per question, and it must be present in 'question_options'.
- The output must be valid JSON and parsable as-is (e.g., using Python's json.loads).
- Do not include explanations, comments, or any text outside the JSON.

Transcript:
{transcript}
"""


def get_video_id(url):
    """Returns the video id of a YouTube url."""
    if 'youtu.be/' in url:
        return url.split('youtu.be/')[1].split('?')[0]
    if 'v=' in url:
        return url.split('v=')[1].split('&')[0]
    return None


def build_video_url(video_id):
    """Builds the clean YouTube url from a video id."""
    return f'https://www.youtube.com/watch?v={video_id}'


def download_audio(video_url, tmp_filename):
    """Downloads the audio track of a YouTube video."""
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": tmp_filename,
        "quiet": True,
        "noplaylist": True,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([video_url])


def transcribe_audio(tmp_filename):
    """Converts an audio file to text."""
    model = whisper.load_model('turbo')
    result = model.transcribe(tmp_filename)
    return result['text']


def ask_gemini(transcript):
    """Sends the transcript to Gemini and returns the answer."""
    client = genai.Client()
    response = client.models.generate_content(
        model='gemini-3.8-flash',
        contents=QUIZ_PROMPT.format(transcript=transcript)
    )
    return response.text


def parse_quiz(answer):
    """Removes markdown and converts the answer to a dictionary."""
    cleaned = answer.replace('```json', '').replace('```JSON', '')
    cleaned = cleaned.replace('```', '').strip()
    return json.loads(cleaned)
