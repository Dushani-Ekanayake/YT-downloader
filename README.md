
Simple Python YouTube Downloader
This is a robust, single-file Python script designed to download the highest quality MP4 stream from a given YouTube video URL. It uses the pytube library and includes advanced URL cleaning and error handling to maximize success rates.

✨ Features
Highest Quality Download: Automatically selects the highest progressive MP4 stream (usually 720p/360p).

Adaptive Stream Fallback: Detects and handles higher-resolution adaptive streams (video-only) if no progressive stream is available.

Robust URL Cleaning: Automatically cleans up shared links (e.g., those containing ?si=...) to prevent common HTTP Error 400 issues.

Error Handling: Catches and reports specific Pytube errors like Video Unavailable, Invalid URL, and other Pytube-specific exceptions.

Default Output Directory: Saves files to a dedicated folder in your system's Downloads directory (~/Downloads/YT_Downloads).

⚙️ Prerequisites
You must have Python 3 installed on your system.

🚀 Installation
1. Install the Pytube Library
Open your terminal or command prompt and run:

pip install pytube

2. Get the Script
Save the provided code (named youtube_downloader.py) into a file on your computer.

💻 Usage
Open your terminal or command prompt.

Navigate to the directory where you saved youtube_downloader.py.

Run the script using Python:

python youtube_downloader.py

The script will prompt you to enter the full YouTube URL.

⚠️ Troubleshooting the "HTTP Error 400: Bad Request"
The HTTP Error 400 is the most common issue with pytube, even with perfect code. YouTube frequently updates its video encryption logic (the cipher signature), temporarily breaking the public library version.

To fix this, you need to install the latest, unreleased patch directly from the pytube developers on GitHub.

1. Install Git (If needed)
If the next command fails because git is not recognized, you must first install Git for Windows (or your operating system):

Download and Install Git

2. Apply the Patch
After installing Git (and reopening your terminal), run this command to install the development version:

pip install git+[https://github.com/pytube/pytube.git](https://github.com/pytube/pytube.git)

This ensures you have the most up-to-date decryption logic, which should resolve the 400 error.
