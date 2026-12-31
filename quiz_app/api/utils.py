import yt_dlp
import whisper

def get_video_id(url):
    """Returns the video id of a YouTube url."""
    if 'youtu.be/' in url:
        return url.split('youtu.be/')[1].split('?')[0]
    if 'v=' in url:
        return url.split('v=')[1].split('&')[0]
    return None

def build_video_url(video_id):
    """Builds the clean YouTube url from a video id"""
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
