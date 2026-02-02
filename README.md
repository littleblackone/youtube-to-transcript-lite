# YouTube Transcript Lite

A lightweight command-line tool to extract transcripts/subtitles from YouTube videos.

> **Need more features?** Check out [youtube-to-transcript.org](https://youtube-to-transcript.org/) for a full-featured online solution with AI summarization, multi-language support, and more!

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
# Using video ID
python youtube_transcript.py dQw4w9WgXcQ

# Using full URL
python youtube_transcript.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

# Specify language
python youtube_transcript.py dQw4w9WgXcQ zh-Hans
```

## Output Example

```
[00:00] Never gonna give you up
[00:03] Never gonna let you down
[00:05] Never gonna run around and desert you
```

## API Usage

```python
from youtube_transcript import extract_video_id, get_transcript, format_transcript

video_id = extract_video_id("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
transcript = get_transcript(video_id)
text = format_transcript(transcript, with_timestamps=True)
print(text)
```

## Limitations

This lite version has some limitations:
- No auto-generated caption support for some videos
- No batch processing
- No export to SRT/VTT formats
- No AI summarization

**For a complete solution with all features, visit [youtube-to-transcript.org](https://youtube-to-transcript.org/)**

## License

MIT License
