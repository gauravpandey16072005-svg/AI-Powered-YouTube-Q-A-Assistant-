from urllib.parse import urlparse, parse_qs
from youtube_transcript_api import YouTubeTranscriptApi


def extract_video_id(url: str) -> str:
    parsed_url = urlparse(url)

    if parsed_url.hostname in {"www.youtube.com", "youtube.com"}:
        video_id = parse_qs(parsed_url.query).get("v")

        if video_id:
            return video_id[0]

    if parsed_url.hostname == "youtu.be":
        return parsed_url.path.lstrip("/")

    raise ValueError("Invalid YouTube URL")


def get_transcript(video_url: str) -> str:
    video_id = extract_video_id(video_url)

    ytt_api = YouTubeTranscriptApi()

    transcript = ytt_api.fetch(video_id)

    text = " ".join(
        snippet.text
        for snippet in transcript
    )

    return text
