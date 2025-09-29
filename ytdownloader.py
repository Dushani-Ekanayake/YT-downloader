import os
from pytube import YouTube
from pytube.exceptions import VideoUnavailable, RegexMatchError, PytubeError # Corrected exception import
from typing import Optional
import re
from urllib.parse import urlparse, parse_qs

def download_youtube_video(url: str, output_path: Optional[str] = None):
    """
    Downloads the highest resolution MP4 stream of a YouTube video.

    Args:
        url: The public URL of the YouTube video.
        output_path: Optional directory path where the video will be saved.
                     If None, the current working directory is used.
    """
    print(f"--- Starting Download Process ---")
    
    # 1. Validate output path
    if output_path:
        if not os.path.isdir(output_path):
            try:
                os.makedirs(output_path)
                print(f"Created output directory: {output_path}")
            except OSError as e:
                print(f"Error creating directory {output_path}: {e}")
                return
    else:
        output_path = os.getcwd()

    try:
        # CRITICAL FIX: Clean and standardize the URL to prevent HTTP 400 errors.
        # This handles both 'youtu.be' short links and 'youtube.com/watch?v=' links.
        video_url = url
        parsed_url = urlparse(url)
        video_id = None

        if 'youtube.com' in parsed_url.netloc and parsed_url.path == '/watch':
            # Handle standard YouTube link: youtube.com/watch?v=...
            query_params = parse_qs(parsed_url.query)
            if 'v' in query_params:
                video_id = query_params['v'][0]
        elif 'youtu.be' in parsed_url.netloc:
            # Handle short YouTube link: youtu.be/video_id
            video_id = parsed_url.path.strip('/')
        
        if video_id:
            # Reconstruct the standard, clean URL
            video_url = f"https://www.youtube.com/watch?v={video_id}"
            print(f"Cleaned URL successfully: {video_url}")
        else:
            print("Warning: Could not parse video ID from URL. Using original URL.")


        # 2. Create a YouTube object
        yt = YouTube(video_url) # Use the cleaned URL here

        # Optional: Print video details
        print(f"\nTitle: {yt.title}")
        print(f"Author: {yt.author}")
        print(f"Views: {yt.views:,}")
        
        # 3. Filter for the highest resolution stream (usually 1080p, 720p, etc.)
        # We filter for 'mp4' files which typically contain both audio and video
        # The 'first()' method gets the stream with the highest resolution/bitrate
        # that satisfies the filter (in this case, all progressive streams, if available)
        video_stream = yt.streams.filter(progressive=True, file_extension='mp4').order_by('resolution').desc().first()
        
        if not video_stream:
            # Fallback for adaptive streams (separate video and audio) - common for 1080p+
            print("\nProgressive stream not found. Searching for highest resolution adaptive stream...")
            
            # Get highest video-only stream
            video_only_stream = yt.streams.filter(only_video=True, file_extension='mp4').order_by('resolution').desc().first()
            # Get highest audio-only stream
            audio_only_stream = yt.streams.filter(only_audio=True, file_extension='mp4').order_by('abr').desc().first()
            
            if video_only_stream and audio_only_stream:
                print(f"Found Video Stream: {video_only_stream.resolution}, {video_only_stream.fps}fps")
                print(f"Found Audio Stream: {audio_only_stream.abr}")
                print("NOTE: pytube currently cannot automatically merge separate video/audio streams.")
                print("Downloading the video-only stream. You will need a tool like ffmpeg to merge audio later.")
                video_stream = video_only_stream
            else:
                print("Could not find a suitable video or audio stream to download.")
                return

        
        print(f"\nSelected Stream Resolution: {video_stream.resolution}")
        print(f"File Size: {video_stream.filesize / (1024*1024):.2f} MB")

        # 4. Start the download
        print(f"Downloading to: {output_path}...")
        
        # This function performs the actual download
        video_stream.download(output_path=output_path)
        
        print("\n--- Download Successful! ---")
        print(f"Video saved as: {video_stream.default_filename} in {output_path}")

    except VideoUnavailable: # Using direct class name
        print("\nError: The video is unavailable or restricted.")
    except RegexMatchError: # Using direct class name
        print("\nError: The provided URL is not a valid YouTube URL.")
    except PytubeError as e: # Using direct class name
        print(f"\nA Pytube-specific error occurred: {e}")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")


if __name__ == "__main__":
    # Define the default path where you want to save the videos (optional)
    # The home directory is a safe and common location.
    # Replace 'Videos' with your preferred folder name.
    default_download_dir = os.path.join(os.path.expanduser('~'), 'Downloads', 'YT_Downloads')

    # Get the URL from the user
    video_url_input = input("Please enter the YouTube video URL: ")
    
    # The URL cleaning logic has been moved inside the download_youtube_video function
    # to use the new robust URL parsing logic, which should handle the issue.

    # You can pass the path as the second argument, or leave it blank to use the script's directory.
    download_youtube_video(video_url_input, output_path=default_download_dir)
