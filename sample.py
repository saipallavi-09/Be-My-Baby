import os
import re
import time
from pathlib import Path

SONG_FILE = "song1.mp3"
LYRICS_FILE = "lyrics.lrc"

# Adjust this value (in seconds) for your media player's startup delay
DELAY_OFFSET = 4.1

def parse_lrc(file_path):
    lyrics = []
    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            matches = re.findall(r"\[(\d+):(\d+\.\d+)\](.*)", line)
            for minute, second, text in matches:
                timestamp = int(minute) * 60 + float(second)
                lyrics.append((timestamp, text.strip()))
    return sorted(lyrics)

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def type_text(text, speed=0.045):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(speed)
    print()

def show_lyrics(lyrics):
    start = time.time()
    history = []  # Stores the lines that have already been displayed

    for timestamp, line in lyrics:
        adjusted_target = timestamp + DELAY_OFFSET
        
        while time.time() - start < adjusted_target:
            time.sleep(0.01)

        clear()
        print("🎵 Be My Baby 🎵\n")
        
        # 1. Print the previous lines so they stay visible
        for old_line in history:
            print(f"  {old_line}")
        
        # 2. Type out the current brand-new line with the cool effect
        print(" ", end="")
        type_text(line)
        
        # 3. Add the current line to our history archive
        history.append(line)
        
        # Optional: Prevent the terminal from overflowing. 
        # Keeps only the 5 most recent lines visible.
        if len(history) > 5:
            history.pop(0)

def main():
    song_path = Path(SONG_FILE)
    lyrics_path = Path(LYRICS_FILE)

    if not song_path.exists() or not lyrics_path.exists():
        print("Make sure both your song and lyrics files exist!")
        return

    lyrics = parse_lrc(lyrics_path)

    input("Press Enter to start song + lyrics...")

    os.startfile(song_path.absolute()) if os.name == "nt" else os.system(f"open '{song_path.absolute()}'")
    
    show_lyrics(lyrics)

if __name__ == "__main__":
    main()