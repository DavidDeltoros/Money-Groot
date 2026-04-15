"""
YouTube Transcript Downloader
Usage: python download_transcript.py VIDEO_ID [LANGUAGE]
Example: python download_transcript.py LkC0rkA0sxo en
"""

import sys
from youtube_transcript_api import YouTubeTranscriptApi


def download_transcript(video_id: str, language: str = "en"):
    ytt_api = YouTubeTranscriptApi()

    print(f"Downloading transcript for: https://youtube.com/watch?v={video_id}")

    try:
        transcript = ytt_api.fetch(video_id, languages=[language])
        full_text = " ".join([entry.text for entry in transcript.snippets])

        output_file = f"transcript_{video_id}.txt"
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(full_text)

        print(f"Saved: {output_file} ({len(full_text):,} characters)")
        return full_text

    except Exception as e:
        print(f"Error: {e}")

        # Try listing available languages
        try:
            transcript_list = ytt_api.list(video_id)
            print(f"\nAvailable transcripts:")
            for t in transcript_list:
                print(f"  - {t.language} ({t.language_code})")
        except:
            pass

        return None


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python download_transcript.py VIDEO_ID [LANGUAGE]")
        sys.exit(1)

    video_id = sys.argv[1]
    language = sys.argv[2] if len(sys.argv) > 2 else "en"
    download_transcript(video_id, language)
