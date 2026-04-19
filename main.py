import os
import sys
import logging
import yt_dlp

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("download_progress.log"),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

def download_and_convert(url, video_dir, audio_dir):
    """
    Downloads a video from YouTube and converts it to MP3.
    """
    logger.info(f"Starting process for: {url}")
    
    # More flexible format selection to avoid "format not available" errors
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',
        'outtmpl': os.path.join(video_dir, '%(title)s.%(ext)s'),
        'noplaylist': True,
        'quiet': True,
        'no_warnings': True,
        # 'cookiesfrombrowser': ('chrome',), # Commented out as it causes 'format not available' errors on some videos
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'keepvideo': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # Get info first to check for existence
            info = ydl.extract_info(url, download=False)
            title = info.get('title', 'Unknown Title')
            
            # Simple check: does any MP3 with this title exist in mp3 folder?
            # We use a glob-like check or just the exact sanitized name
            sanitized_title = "".join([c for c in title if c.isalpha() or c.isdigit() or c==' ']).strip()
            # However, yt-dlp's sanitization is better. Let's just use its prepared filename.
            video_filepath = ydl.prepare_filename(info)
            base_name = os.path.splitext(os.path.basename(video_filepath))[0]
            target_audio_path = os.path.join(audio_dir, f"{base_name}.mp3")

            if os.path.exists(target_audio_path):
                logger.info(f"Skipping (already exists): {base_name}")
                return

            # Now download for real
            logger.info(f"Downloading: {title}")
            ydl.download([url])
            
            # Move audio to mp3 folder
            source_audio_path = os.path.join(video_dir, f"{base_name}.mp3")
            if os.path.exists(source_audio_path):
                os.rename(source_audio_path, target_audio_path)
                logger.info(f"Successfully processed: {base_name}")
            else:
                logger.warning(f"Audio file not found at {source_audio_path}")
                
    except Exception as e:
        logger.error(f"Failed to process {url}: {str(e)}")

def main():
    video_dir = "mp4"
    audio_dir = "mp3"
    url_file = "urls.txt"

    # Create directories if they don't exist
    for d in [video_dir, audio_dir]:
        if not os.path.exists(d):
            os.makedirs(d)
            logger.info(f"Created directory: {d}")

    if not os.path.exists(url_file):
        with open(url_file, 'w') as f:
            f.write("# Paste your YouTube URLs here, one per line\n")
        logger.info(f"Created {url_file}. Please add your URLs to it.")
        print(f"\nCreated {url_file}. Please paste your YouTube URLs in it and run the script again.")
        return

    with open(url_file, 'r') as f:
        urls = [line.strip() for line in f if line.strip() and not line.startswith('#')]

    if not urls:
        logger.info("No URLs found in urls.txt.")
        return

    logger.info(f"Found {len(urls)} URLs. Starting processing...")
    
    for i, url in enumerate(urls, 1):
        logger.info(f"--- Processing {i}/{len(urls)} ---")
        download_and_convert(url, video_dir, audio_dir)

    logger.info("All tasks completed.")

if __name__ == "__main__":
    main()
