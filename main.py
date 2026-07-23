import sys
import base64
import subprocess
import os

def download_and_encode_video(video_id):
    """
    Download a YouTube video using yt-dlp and encode it to base64
    """
    try:
        # Create a temporary filename for the downloaded video
        output_file = f"{video_id}.mp4"
        
        # Download the video using yt-dlp
        url = f"https://www.youtube.com/watch?v={video_id}"
        subprocess.run(
            ["yt-dlp", "-f", "best", "-o", output_file, url],
            check=True,
            capture_output=True
        )
        
        # Read the video file and encode to base64
        with open(output_file, "rb") as f:
            video_data = f.read()
            encoded_data = base64.b64encode(video_data).decode('utf-8')
        
        # Clean up the temporary file
        os.remove(output_file)
        
        return encoded_data
    
    except subprocess.CalledProcessError as e:
        return f"Error downloading video: {e}"
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <video_id>")
        print("Example: python main.py dQw4w9WgXcQ")
    else:
        video_id = sys.argv[1]
        result = download_and_encode_video(video_id)
        print(result)
