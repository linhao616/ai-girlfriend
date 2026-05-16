import os

SUBTITLE_FILE = "assets/subtitles/current.txt"


def update_subtitle(text):
    os.makedirs("assets/subtitles", exist_ok=True)

    with open(SUBTITLE_FILE, "w", encoding="utf-8") as f:
        f.write(text)