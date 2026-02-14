#!/usr/bin/env python3


import sys
import os


def download_videos(singer, n):
    print(f"[INFO] Pretending to download {n} videos for '{singer}'.")
    # TODO: implement using yt_dlp or similar
    return [f"video_{i+1}.mp4" for i in range(n)]


def convert_to_audio(video_files):
    print("[INFO] Pretending to convert videos to audio.")
    # TODO: implement conversion
    return [v.replace(".mp4", ".mp3") for v in video_files]


def cut_audio(audio_files, seconds):
    print(f"[INFO] Pretending to trim each file to {seconds} seconds.")
    # TODO: implement trimming
    return audio_files


def merge_audios(audio_files, output):
    print(f"[INFO] Pretending to merge into {output}.")
    # TODO: implement merging
    with open(output, "w") as f:
        f.write("dummy output")
    return output


def main():
    if len(sys.argv) != 5:
        print("Error: Incorrect number of parameters.")
        print("Usage: python <program.py> <SingerName> <NumberOfVideos> <AudioDuration> <OutputFileName>")
        sys.exit(1)

    singer = sys.argv[1]

    try:
        n = int(sys.argv[2])
        duration = int(sys.argv[3])
    except ValueError:
        print("Error: NumberOfVideos and AudioDuration must be integers.")
        sys.exit(1)

    output = sys.argv[4]

    if n <= 0:
        print("Error: NumberOfVideos must be positive.")
        sys.exit(1)

    if duration <= 0:
        print("Error: AudioDuration must be positive.")
        sys.exit(1)

    try:
        videos = download_videos(singer, n)
        audios = convert_to_audio(videos)
        trimmed = cut_audio(audios, duration)
        result = merge_audios(trimmed, output)
        print(f"[SUCCESS] Created: {result}")
    except Exception as e:
        print("Error:", str(e))
        sys.exit(1)


if __name__ == "__main__":
    main()
