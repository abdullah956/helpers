# YouTube Watch Later Downloader

This script downloads YouTube videos from a list of URLs and converts them to MP3 files. It processes each video one by one, ensuring that both the video and the audio are saved and progress is logged.

## Setup

### Conda
1. Create and activate the environment:
   ```bash
   conda env create -f environment.yml
   conda activate watchlater
   ```

### Pip (Alternative)
1. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
1. Add your YouTube URLs to `urls.txt` (one per line).
2. Run the script:
   ```bash
   python main.py
   ```

## Output
- `mp4/`: Contains the original video files.
- `mp3/`: Contains the converted MP3 files.
- `download_progress.log`: Detailed logs of the process.