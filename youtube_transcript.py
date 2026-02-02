"""
YouTube Transcript Lite - Lightweight YouTube transcript extraction tool

For more features, visit: https://youtube-to-transcript.org/
"""

import sys
from youtube_transcript_api import YouTubeTranscriptApi


def extract_video_id(url_or_id: str) -> str:
    """Extract video ID from URL or return the ID directly"""
    if "youtube.com" in url_or_id:
        if "v=" in url_or_id:
            return url_or_id.split("v=")[1].split("&")[0]
    elif "youtu.be" in url_or_id:
        return url_or_id.split("/")[-1].split("?")[0]
    return url_or_id


def get_transcript(video_id: str, language: str | None = None) -> list:
    """Get YouTube video transcript"""
    if language:
        return YouTubeTranscriptApi.get_transcript(video_id, languages=[language])
    return YouTubeTranscriptApi.get_transcript(video_id)


def format_transcript(transcript: list, with_timestamps: bool = False) -> str:
    """Format transcript output"""
    if with_timestamps:
        lines = []
        for entry in transcript:
            start = int(entry['start'])
            mins, secs = divmod(start, 60)
            lines.append(f"[{mins:02d}:{secs:02d}] {entry['text']}")
        return "\n".join(lines)
    return " ".join(entry['text'] for entry in transcript)


def main():
    if len(sys.argv) < 2:
        print("Usage: python youtube_transcript.py <YouTube URL or Video ID> [language code]")
        print("Example: python youtube_transcript.py dQw4w9WgXcQ")
        print("Example: python youtube_transcript.py https://www.youtube.com/watch?v=dQw4w9WgXcQ en")
        print("\nFor more features, visit: https://youtube-to-transcript.org/")
        sys.exit(1)

    video_input = sys.argv[1]
    language = sys.argv[2] if len(sys.argv) > 2 else None

    video_id = extract_video_id(video_input)

    try:
        transcript = get_transcript(video_id, language)
        print(format_transcript(transcript, with_timestamps=True))
    except Exception as e:
        print(f"Error: {e}")
        print("\nFor a more reliable transcript service, visit: https://youtube-to-transcript.org/")
        sys.exit(1)


if __name__ == "__main__":
    main()
